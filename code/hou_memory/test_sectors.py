"""The sectors world on the real engine, with scripted beings and no model."""
import random
import tempfile
import unittest

try:
    import sectors
    from terralingua.environment.grid_env import OpenGridWorld
except ImportError:  # needs the newer engine; run with code/terralingua-relational-memory/.venv
    raise unittest.SkipTest("needs the newer engine in code/terralingua-relational-memory")

TAGS = [f"being{i}" for i in range(10)]
GRID = 32  # as in SECTOR_SIM_ARGS: sector 0 is columns 1-15, the wall column 16, sector 1 is columns 17-30
World = sectors.world_class(OpenGridWorld)


def world(options=None, tags=TAGS, poses=None):
    """With poses, the beings start there and the scenario's own start is skipped."""
    env = World(grid_size=GRID, vision_radius=6, init_agent_energy=50, lifespan=400, init_food=0, food_spawn_rate=0,
                max_food_value=8.0, log_path=tempfile.mkdtemp(), headless=True)
    for rules in sectors.build(options or sectors.Options()):
        env.attach(rules)
    for i, tag in enumerate(tags):
        env.add_agent(tag, f"B{i}", "text")
    env.restart_env(seed=3, agent_poses=poses)
    if poses:
        rules_of(env).state["started"] = True
    return env


def rules_of(env):
    return next(m for m in env.mechanics if isinstance(m, sectors.Sectors))


def stay(env, turns=1):
    for _ in range(turns):
        result = env.step({t: {"action": "move", "params": {"direction": "stay"}} for t in env.agent_registry})
    return result


def names_in_view(obs, me):
    return {str(item) for things in obs["observation"].values() for item in things
            if str(item) not in ("X", me) and not str(item).startswith("A(")
            and not str(item).replace(".", "", 1).isdigit()}


class Foragers:
    """Each goes for the nearest food it can see, and otherwise walks on in one direction."""

    def __init__(self, env):
        self.env, self.rules, self.luck, self.heading = env, rules_of(env), random.Random(5), {}

    def moves(self):
        env, moves, taken = self.env, {}, set()
        for tag in sorted(env.agent_registry, key=lambda t: env.agent_energy[t]):  # the hungriest picks first
            here = env.agent_pos[tag]
            food = [p for p in env.food if p not in taken and env.distance(p, here) <= env.vision_radius]
            if food:
                goal = min(food, key=lambda p: (env.distance(p, here), p))
                taken.add(goal)
                d = next((d for d, (dx, dy) in sectors.MOVES.items()
                          if (dx and (goal[0] - here[0]) * dx > 0) or (dy and (goal[1] - here[1]) * dy > 0)), "stay")
            else:
                open_ = self.rules._open(env, tag)
                if self.heading.get(tag) not in open_ or self.luck.random() < 0.1:
                    self.heading[tag] = self.luck.choice(open_)
                d = self.heading[tag]
            moves[tag] = d
        return {t: {"action": "move", "params": {"direction": d}} for t, d in moves.items()}


class SectorsTest(unittest.TestCase):
    def test_the_layout_has_walls_around_and_between_the_sectors(self):
        two = sectors.Layout(48, 2)
        self.assertEqual(two.kinds, ["Feast", "Famine"])
        self.assertEqual(len(set(two.landmarks)), 2)
        self.assertTrue(all(two.sector(p) is None for p in [(0, 5), (47, 5), (5, 0), (5, 47), (5, 24)]))
        self.assertEqual((two.sector((1, 23)), two.sector((46, 25))), (0, 1))
        four = sectors.Layout(48, 4)
        self.assertEqual(four.kinds, ["Feast", "Famine", "Famine", "Feast"])  # no two Feasts side by side
        self.assertEqual(len(set(four.landmarks)), 4)
        self.assertIsNone(four.sector((24, 5)))
        self.assertTrue(all(len(four.cells(i)) >= 22 * 22 for i in range(4)))  # far larger than one view

    def test_a_wall_blocks_a_move_and_leaves_the_direction_off_the_menu(self):
        env = world(tags=["a", "b"], poses={"a": (1, 15), "b": (25, 25)})
        self.assertNotIn("up", env.agent_avail_actions["a"]["move"]["params"]["direction"])
        self.assertNotIn("right", env.agent_avail_actions["a"]["move"]["params"]["direction"])
        for direction in ("up", "right"):  # up is the edge of the map, right is the wall between the sectors
            infos = env.step({"a": {"action": "move", "params": {"direction": direction}}})[-1]
            self.assertEqual(env.agent_pos["a"], (1, 15))
            self.assertIn("A wall blocks the way", infos["a"]["Action outcome"])
        env.step({"a": {"action": "move", "params": {"direction": "down"}}})
        self.assertEqual(env.agent_pos["a"], (2, 15))

    def test_nobody_sees_or_reaches_past_a_wall_or_across_the_edge(self):
        env = world(tags=["a", "b", "c"], poses={"a": (2, 14), "b": (2, 18), "c": (29, 14)})
        obs = stay(env)[0]
        self.assertEqual(names_in_view(obs["a"], "B0"), set())  # b is 4 steps away, past the wall
        self.assertEqual(names_in_view(obs["c"], "B2"), set())  # a is 27 rows away, 5 if the map wrapped
        self.assertEqual(obs["a"]["observation"][(0, 2)], ["X"])  # the wall itself
        self.assertNotIn((0, 4), obs["a"]["observation"])  # b's cell, in the other sector
        self.assertEqual(env.agents_within("a", 6), [])
        energy = dict(env.agent_energy)
        env.step({"a": {"action": "give", "params": {"target": "B1", "amount": 5}}})
        self.assertEqual(env.agent_energy["b"], energy["b"] - 1)  # only the turn's own cost

    def test_landmarks_and_food_stay_inside_their_sectors(self):
        env = world()
        layout = rules_of(env).layout(env)
        stay(env)
        for tag in TAGS:  # standing still, they would starve before the end
            env.agent_energy[tag] = 1000
        marks = {a.name: env.artifact_location[a.name][1] for a in env.artifacts.values() if a.art_type == "landmark"}
        self.assertEqual(marks, {layout.landmarks[i]: layout.centre(i) for i in range(2)})
        feast = famine = 0
        for _ in range(60):
            before = set(env.food)
            stay(env)
            for p in set(env.food) - before:
                self.assertIsNotNone(layout.sector(p))
                self.assertFalse(env.pos_to_agent[p])  # never under a being
                feast, famine = (feast + 1, famine) if layout.kinds[layout.sector(p)] == "Feast" else (feast, famine + 1)
        self.assertGreater(feast, 4 * famine)
        # a being beside the well sees it
        env._update_agent_pos(agent="being0", new_pos=(layout.centre(0)[0], layout.centre(0)[1] + 1))
        obs = stay(env)[0]
        self.assertIn(f"A(landmark,fixed): {layout.landmarks[0]}", obs["being0"]["observation"][(0, -1)])

    def test_beings_in_sight_at_the_warning_go_to_different_sectors(self):
        options = sectors.Options()
        env = world(options)
        stay(env, options.shuffle_interval - options.advance_notice - 1)
        layout = rules_of(env).layout(env)
        poses = {  # everyone far apart but two pairs in sight of each other, being0 and 1, being2 and 3
                 "being0": (3, 3), "being1": (3, 7), "being2": (3, 20), "being3": (6, 20),
                 "being4": (15, 3), "being5": (28, 3), "being6": (28, 12), "being7": (15, 28),
                 "being8": (28, 28), "being9": (28, 20)}
        for tag, pos in poses.items():
            env._update_agent_pos(agent=tag, new_pos=pos)
        infos = stay(env)[-1]  # the warning
        dest = dict(rules_of(env).state["dest"])
        self.assertNotEqual(dest["being0"], dest["being1"])
        self.assertNotEqual(dest["being2"], dest["being3"])
        self.assertEqual(sorted(dest.values()), [0] * 5 + [1] * 5)
        self.assertIn(f"In {options.advance_notice} turns you will be moved to the {layout.name(dest['being0'])}",
                      infos["being0"]["Sector"])
        env._update_agent_pos(agent="being1", new_pos=(5, 6))  # walking apart or together after the warning changes nothing
        infos = stay(env, options.advance_notice)[-1]
        for tag in TAGS:
            self.assertEqual(layout.sector(env.agent_pos[tag]), dest[tag])
            self.assertIn(f"You have been moved to the {layout.name(dest[tag])}", infos[tag]["Sector"])
            self.assertEqual(env.agents_within(tag, env.vision_radius), [])  # set down out of sight

    def test_children_and_newcomers_are_never_put_in_a_wall(self):
        env = world(tags=["a"], poses={"a": (10, 15)})
        layout = rules_of(env).layout(env)
        for _ in range(50):
            self.assertEqual(layout.sector(env._offspring_position((10, 15))), 0)
            self.assertIsNotNone(layout.sector(env._random_free_pos()))

    def test_the_rendered_frame_shows_the_walls(self):
        env = world(tags=["a"], poses={"a": (10, 10)})
        frame = env.render(mode="rgb_array")
        cell = env._cell_size

        def colour(x, y):
            return tuple(int(v) for v in frame[x * cell + cell // 2, y * cell + cell // 2])
        self.assertEqual(colour(10, 16), sectors.WALL_COLOR)
        self.assertEqual(colour(0, 10), sectors.WALL_COLOR)
        self.assertNotEqual(colour(20, 20), sectors.WALL_COLOR)

    def test_a_hungry_being_is_told_to_eat(self):
        env = world()
        env.agent_energy["being0"] = 12
        infos = stay(env)[-1]
        self.assertIn("Step onto food", infos["being0"]["Hunger"])
        self.assertNotIn("Hunger", infos["being1"])

    def test_foragers_mostly_live_through_the_moves_and_meet_again_often(self):
        """Returns counted as `world.py` counts them, past a 30-turn warm-up: a being
        sees another again after more than 20 turns out of sight."""
        env, warmup, away = world(), 30, 20
        walk, seen, returns = Foragers(env), {t: {} for t in TAGS}, 0
        names = set(env.agent_names.values())
        for _ in range(300):
            obs = env.step(walk.moves())[0]
            tick = env.step_count
            for tag in env.agent_registry:
                for other in names_in_view(obs[tag], env.agent_names[tag]) & names:
                    if tick > warmup and other in seen[tag] and tick - seen[tag][other] > away:
                        returns += 1
                    seen[tag][other] = tick
        # Famine starves some of these walkers, who cannot beg or share, but it does not empty the world
        self.assertGreaterEqual(len(env.agent_registry), 8)
        self.assertGreaterEqual(returns, 50)


if __name__ == "__main__":
    unittest.main()
