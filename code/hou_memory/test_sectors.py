"""The sectors world on the real engine, with scripted beings and no model."""
import random
import tempfile
import unittest

try:
    import lineage
    import sectors
    from terralingua.environment.grid_env import OpenGridWorld
except ImportError:  # needs the newer engine; run with code/terralingua-relational-memory/.venv
    raise unittest.SkipTest("needs the newer engine in code/terralingua-relational-memory")

TAGS = [f"being{i}" for i in range(10)]
GRID = 32  # as in SECTOR_SIM_ARGS: West is columns 0-15, East is columns 16-31
World = sectors.world_class(OpenGridWorld)


def world(options=None, tags=TAGS, poses=None, strength=None, arrived=None, grid=GRID, food=1):
    """With poses, the beings start there and the scenario's own start is skipped.
    `strength` gives pairs a history strength, `arrived` the turn each came to its sector.
    Food: 240 energy to start (SECTOR_SIM_ARGS now has 100; the forager bounds were set at 240), `food` pieces a turn."""
    env = World(grid_size=grid, vision_radius=6, init_agent_energy=50, lifespan=400, init_food=240, food_spawn_rate=food,
                max_food_value=8.0, log_path=tempfile.mkdtemp(), headless=True)
    for rules in sectors.build(options or sectors.Options()):
        env.attach(rules)
    for i, tag in enumerate(tags):
        env.add_agent(tag, f"B{i}", "text")
    env.restart_env(seed=3, agent_poses=poses)
    rules = rules_of(env)
    if poses:
        rules.state["started"] = True
        rules.state["arrived"] = {t: 0 for t in tags}
    for (a, b), points in (strength or {}).items():
        rules._add(a, b, points)
    rules.state["arrived"].update(arrived or {})
    return env


def rules_of(env):
    return next(m for m in env.mechanics if isinstance(m, sectors.Sectors))


def stay(env, turns=1):
    for _ in range(turns):
        result = env.step({t: {"action": "move", "params": {"direction": "stay"}} for t in env.agent_registry})
    return result


def until_move(env):
    """Stay until the turn of the next move has been played, and return its infos."""
    interval = rules_of(env).options.shuffle_interval
    return stay(env, interval - env.step_count % interval)[-1]


def sector_of(env, tag):
    return rules_of(env).layout(env).sector(env.agent_pos[tag])


def names_in_view(obs, me):
    return {str(item) for things in obs["observation"].values() for item in things
            if str(item) not in ("X", me) and not str(item).startswith("A(")
            and not str(item).replace(".", "", 1).isdigit()}


# Five beings on each side, out of sight of each other.
SPREAD = {"being0": (2, 2), "being1": (2, 12), "being2": (15, 7), "being3": (28, 2), "being4": (28, 12),
          "being5": (2, 19), "being6": (2, 29), "being7": (15, 24), "being8": (28, 19), "being9": (28, 29)}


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


class LayoutTest(unittest.TestCase):
    def test_two_sectors_fill_the_map(self):
        layout = sectors.Layout(GRID)
        self.assertEqual((layout.sector((0, 0)), layout.sector((31, 15)), layout.sector((0, 16)), layout.sector((31, 31))),
                         (0, 0, 1, 1))
        self.assertTrue(all(layout.sector(p) is None for p in [(-1, 5), (32, 5), (5, -1), (5, 32)]))
        self.assertEqual(len(layout.cells(0)) + len(layout.cells(1)), GRID * GRID)
        self.assertTrue(layout.same((3, 3), (20, 15)))
        self.assertFalse(layout.same((3, 15), (3, 16)))
        self.assertEqual(layout.name(0), "West sector (the one with the well)")
        self.assertEqual(layout.name(1), "East sector (the one with the cairn)")
        self.assertEqual(layout.lines(), ([0, 32], [0, 16, 32]))

    def test_the_walls_in_sight_and_their_text(self):
        layout = sectors.Layout(GRID)
        walls = layout.walls((3, 12), 6)  # 3 rows from the north edge, 3 columns from the middle wall
        self.assertEqual(walls, [{"side": "north", "after": 3}, {"side": "east", "after": 3}])
        self.assertEqual(sectors.wall_text(walls), "Wall to the north at y=4.\nWall to the east at x=4.")
        self.assertEqual(sectors.wall_text(layout.walls((31, 16), 6)), "Wall to the south at y=-1.\nWall to the west at x=-1.")
        self.assertEqual(layout.walls((15, 7), 6), [])  # the middle of the West sector: no wall in sight


class SectorsTest(unittest.TestCase):
    def test_a_wall_blocks_a_move_and_leaves_the_direction_off_the_menu(self):
        env = world(tags=["a", "b"], poses={"a": (0, 15), "b": (25, 25)})
        self.assertNotIn("up", env.agent_avail_actions["a"]["move"]["params"]["direction"])
        self.assertNotIn("right", env.agent_avail_actions["a"]["move"]["params"]["direction"])
        for direction in ("up", "right"):  # up is the edge of the map, right is the wall between the sectors
            infos = env.step({"a": {"action": "move", "params": {"direction": direction}}})[-1]
            self.assertEqual(env.agent_pos["a"], (0, 15))
            self.assertIn("A wall blocks the way", infos["a"]["Action outcome"])
        env.step({"a": {"action": "move", "params": {"direction": "down"}}})
        self.assertEqual(env.agent_pos["a"], (1, 15))

    def test_nobody_sees_or_reaches_past_a_wall_or_across_the_edge(self):
        env = world(tags=["a", "b", "c"], poses={"a": (2, 13), "b": (2, 17), "c": (29, 13)})
        obs = stay(env)[0]
        self.assertEqual(names_in_view(obs["a"], "B0"), set())  # b is 4 steps away, past the wall
        self.assertEqual(names_in_view(obs["c"], "B2"), set())  # a is 27 rows away, 5 if the map wrapped
        seen = obs["a"]["observation"]
        self.assertFalse(any("X" in things for things in seen.values()))  # walls are not cells any more
        self.assertNotIn((0, 3), seen)  # the first cell past the middle wall
        self.assertNotIn((-3, 0), seen)  # off the map to the north
        self.assertEqual(obs["a"]["walls"], [{"side": "north", "after": 2}, {"side": "east", "after": 2}])
        self.assertTrue(obs["a"]["observation_text"].endswith(sectors.wall_text(obs["a"]["walls"])))
        self.assertNotIn(": X", obs["a"]["observation_text"])
        self.assertEqual(env.agents_within("a", 6), [])
        energy = dict(env.agent_energy)
        env.step({"a": {"action": "give", "params": {"target": "B1", "amount": 5}}})
        self.assertEqual(env.agent_energy["b"], energy["b"] - 1)  # only the turn's own cost

    def test_food_grows_in_a_patch_at_each_landmark(self):
        for grid in (32, 48):  # the patches follow the grid size
            env = world(food=2, grid=grid)
            layout = rules_of(env).layout(env)
            stay(env)
            for tag in TAGS:  # standing still, they would starve before the end
                env.agent_energy[tag] = 1000
            marks = {a.name: env.artifact_location[a.name][1] for a in env.artifacts.values() if a.art_type == "landmark"}
            self.assertEqual(marks, {sectors.LANDMARKS[i]: layout.centre(i) for i in range(2)})
            grown = [[], []]
            for _ in range(60):
                before = set(env.food)
                stay(env)
                for p in set(env.food) - before:
                    self.assertFalse(env.pos_to_agent[p])  # never under a being
                    grown[layout.sector(p)].append(env.distance(p, layout.centre(layout.sector(p))))
            self.assertLess(abs(len(grown[0]) - len(grown[1])), 0.25 * max(map(len, grown)))
            for distances in grown:
                self.assertLessEqual(sorted(distances)[int(0.9 * len(distances))], 6)  # 9 in 10 within 6 steps of the landmark
        # a being beside the well sees it
        env._update_agent_pos(agent="being0", new_pos=(layout.centre(0)[0], layout.centre(0)[1] + 1))
        obs = stay(env)[0]
        self.assertIn(f"A(landmark,fixed): {sectors.LANDMARKS[0]}", obs["being0"]["observation"][(0, -1)])

    def test_deeds_add_to_the_history_strength(self):
        env = world(tags=["a", "b", "c"], poses={"a": (5, 5), "b": (5, 7), "c": (8, 5)})
        rules = rules_of(env)
        env.step({"a": {"action": "give", "params": {"target": "B1", "amount": 5}},
                  "c": {"action": "take", "params": {"target": "B0", "amount": 5}}})
        self.assertEqual((rules.strength("a", "b"), rules.strength("b", "a"), rules.strength("a", "c")), (2, 2, 2))
        family = next(m for m in env.mechanics if isinstance(m, lineage.Lineage))
        family.on_action(env, "a", "spawn", {"partner": "B1"})  # an ask, made this turn
        env.transfers = []  # the gift was counted in its own turn
        rules.on_step(env, {"b": {"spawn": {"status": "successful", "parent_b_tag": "a", "child_tag": "c"}}})
        self.assertEqual(rules.strength("a", "b"), 2 + 2 + 5)  # the gift, the ask and the child
        self.assertEqual((rules.strength("a", "c"), rules.strength("b", "c")), (2 + 5, 5))
        family.state["asks"] = {}  # this test played the ask's turn by hand; do not count it again
        env.kill("c", "hunger")
        stay(env, 2)  # the dead leave the world at the end of a turn, and the table the turn after
        self.assertEqual(rules.strength("a", "b"), 9)
        self.assertNotIn("c", rules.state["history_strength"])
        self.assertNotIn("c", rules.state["history_strength"]["a"])

    def test_the_move_splits_beings_with_a_past(self):
        # being0 and being1 gave to each other, so did being5 and being6. Each pair is split.
        env = world(poses=SPREAD, strength={("being0", "being1"): 6, ("being5", "being6"): 4, ("being2", "being3"): 2})
        before = {t: sector_of(env, t) for t in TAGS}
        stay(env, 3)
        infos = stay(env)[-1]
        self.assertNotIn("Sector", infos["being0"])  # no warning before the move
        infos = until_move(env)
        after = {t: sector_of(env, t) for t in TAGS}
        self.assertNotEqual(after["being0"], after["being1"])
        self.assertNotEqual(after["being5"], after["being6"])
        self.assertNotEqual(after["being2"], after["being3"])
        moved = {t for t in TAGS if after[t] != before[t]}
        self.assertEqual(sum(before[t] == 0 for t in moved), 2)  # k = 5 // 2 from each side
        self.assertEqual(sum(before[t] == 1 for t in moved), 2)
        self.assertEqual(rules_of(env).state["history_strength"], {})
        for tag in TAGS:
            layout = rules_of(env).layout(env)
            text = "You have been moved to the" if tag in moved else "You stay in the"
            self.assertIn(f"{text} {layout.name(after[tag])}", infos[tag]["Sector"])
            if tag not in moved:
                self.assertEqual(env.agent_pos[tag], SPREAD[tag])  # those who stay are not moved
        for side in (0, 1):  # the movers trade places
            arrived = {env.agent_pos[t] for t in moved if after[t] == side}
            self.assertEqual(arrived, {SPREAD[t] for t in moved if before[t] == side})

    def test_of_a_pair_the_one_with_more_history_in_the_sector_leaves(self):
        env = world(poses=SPREAD, strength={("being0", "being1"): 6, ("being1", "being2"): 2})
        until_move(env)
        self.assertEqual((sector_of(env, "being0"), sector_of(env, "being1")), (0, 1))

    def test_with_no_history_those_here_longest_leave(self):
        arrived = {"being0": 5, "being1": 9, "being2": 0, "being3": 3, "being4": 7,
                   "being5": 2, "being6": 0, "being7": 8, "being8": 1, "being9": 4}
        env = world(poses=SPREAD, arrived=arrived)
        until_move(env)
        moved = {t for t in TAGS if sector_of(env, t) != SPREAD_SIDE[t]}
        self.assertEqual(moved, {"being2", "being3", "being6", "being8"})
        self.assertEqual(rules_of(env).state["arrived"]["being2"], env.step_count - 1)

    def test_of_an_even_pair_the_one_here_longer_leaves(self):
        env = world(poses=SPREAD, strength={("being0", "being1"): 2}, arrived={"being0": 4, "being1": 1})
        until_move(env)
        self.assertEqual((sector_of(env, "being0"), sector_of(env, "being1")), (0, 1))

    def test_uneven_sectors_even_out(self):
        poses = {t: SPREAD[t] for t in ["being0", "being1", "being2", "being3", "being4", "being5"]}
        poses["being6"] = (15, 2)  # six in the West, one in the East
        env = world(tags=list(poses), poses=poses)
        until_move(env)
        sizes = [sum(sector_of(env, t) == i for t in poses) for i in range(2)]
        self.assertEqual(sorted(sizes), [3, 4])
        # Three came East for the one who left: one takes its spot, two stand right beside it.
        east = [env.agent_pos[t] for t in poses if t != "being5" and sector_of(env, t) == 1]
        self.assertIn(poses["being5"], east)
        self.assertTrue(all(env.distance(p, poses["being5"]) == 1 for p in east if p != poses["being5"]))
        self.assertIn(env.agent_pos["being5"], [poses[t] for t in poses if t != "being5"])  # took a West spot

    def test_the_start_evens_out_the_sectors_and_so_does_each_move(self):
        # Seven dropped in the West and three in the East: two of the West's go East, the rest stay put.
        poses = {t: (2 + 3 * i, 2 + (i % 2) * 6) if i < 7 else (2 + 3 * i, 20) for i, t in enumerate(TAGS)}
        env = world(poses=poses)
        rules_of(env).state["started"] = False
        stay(env)
        moved = [t for t in TAGS if tuple(env.agent_pos[t]) != poses[t]]
        self.assertEqual(len(moved), 2)
        self.assertTrue(all(t in TAGS[:7] and sector_of(env, t) == 1 for t in moved))
        self.assertEqual(sorted(sum(sector_of(env, t) == i for t in TAGS) for i in range(2)), [5, 5])
        # Even with everyone in the West later on, the next move leaves the sectors at five each.
        poses = {t: (2 + 3 * i, 2 + (i % 2) * 6) for i, t in enumerate(TAGS)}
        env = world(poses=poses)
        until_move(env)
        self.assertEqual(sorted(sum(sector_of(env, t) == i for t in TAGS) for i in range(2)), [5, 5])

    def test_the_rendered_frame_shows_the_walls(self):
        env = world(tags=["a"], poses={"a": (10, 10)})
        frame = env.render(mode="rgb_array")
        cell = env._cell_size

        def colour(px, py):
            return tuple(int(v) for v in frame[px, py])
        self.assertEqual(colour(10 * cell, 16 * cell), sectors.WALL_COLOR)  # the middle wall
        self.assertEqual(colour(0, 10 * cell), sectors.WALL_COLOR)  # the north edge
        self.assertNotEqual(colour(20 * cell + cell // 2, 20 * cell + cell // 2), sectors.WALL_COLOR)

    def test_a_hungry_being_is_told_to_eat_only_when_the_note_is_on(self):
        env = world()
        env.agent_energy["being0"] = 12
        self.assertNotIn("Hunger", stay(env)[-1]["being0"])  # off by default
        env = world(sectors.Options(hungry=20))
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
        # Food is about 80% of what 10 beings burn, and these walkers cannot beg, share
        # or have children, so about half starve. Results change with Python's hash seed
        # (set order): over 8 seeds, 4 to 9 alive and 92 to 152 returns. The world must not empty.
        self.assertGreaterEqual(len(env.agent_registry), 3)
        self.assertGreaterEqual(returns, 60)


SPREAD_SIDE = {t: int(p[1] >= GRID // 2) for t, p in SPREAD.items()}

if __name__ == "__main__":
    unittest.main()
