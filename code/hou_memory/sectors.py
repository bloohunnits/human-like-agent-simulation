"""Walled sectors of feast and famine, on top of the lineage rules.

Built so beings part for a long time, meet again, and have reasons to beg,
share or steal in between:

- Walls cut the map into 2 or 4 sectors. A one-cell wall runs around the edge
  and between the sectors. Nobody walks through a wall, and nobody sees
  through one: a being sees only its own sector, and wall cells show as X,
  the engine's mark for the edge of the map. The map no longer wraps.
- Each sector is Feast (food grows often) or Famine (food is scarce), and has
  its own landmark, a fixed artifact at its centre (a well, a cairn, ...).
- Every `shuffle_interval` turns the world moves everyone to a sector it chose
  `advance_notice` turns before. At that moment it looks at who is in sight of
  whom and sends such pairs to different sectors, keeping the sectors even.
  Each being is told where it goes, and set down out of sight of the others.
- A being low on energy is told to eat, as in villages.

Walls that block sight and the edge without wrap need the world itself, which
a mechanic cannot reach: `world_class(base)` returns a grid world that keeps
beings and their sight inside their own sector and draws the walls in the
rendered frame. run_hou_new_engine.py swaps it in for a scenario that has one.
The mechanic does the rest: blocked moves, food, landmarks and the shuffle.

Use it with `--scenario sectors --two_parent_spawn --init_food 0
--food_spawn_rate 0` (`make run-sectors`), so all food comes from here.
"""
from math import ceil
from typing import Literal, Tuple

import numpy as np
from pydantic import Field, model_validator

import lineage
from terralingua.environment.artifact import Artifact, register_artifact_type
from terralingua.environment.mechanic import Mechanic

MOVES = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
LANDMARKS = {"Feast": ("well", "orchard"), "Famine": ("cairn", "dead tree")}
WALL_COLOR = (60, 60, 60)
EAT = "Step onto food to eat it."
FAR = 10 ** 6  # the distance between two beings on either side of a wall


@register_artifact_type("landmark")
class LandmarkArtifact(Artifact):
    """A fixed place that marks a sector."""

    description = "A landmark. It marks a place and cannot be moved."

    def __init__(self, *args, **kwargs):
        kwargs["movable"] = False
        super().__init__(*args, **kwargs)

    @property
    def actions(self) -> dict:
        return {}

    def interact(self, agent_name: str, action: str, params: dict, timestamp: int) -> str:
        return ""

    def passive_effect(self, timestamp: int, agent_name: str) -> str:
        return f"The {self.name} stands here."

    def verify_payload(self, payload) -> Tuple[bool, str]:
        return True, ""


class Options(lineage.Options):
    sectors: Literal[2, 4] = Field(2, description="Walled sectors: 2 halves side by side, or 4 quadrants")
    shuffle_interval: int = Field(30, ge=2, description="Turns between moves of everyone to a new sector")
    advance_notice: int = Field(5, ge=1, description="Turns before a move that the sectors are chosen and beings told")
    feast_food: float = Field(2, ge=0, description="Food that grows per turn in a Feast sector, on average")
    famine_food: float = Field(0.25, ge=0, description="Food that grows per turn in a Famine sector, on average")
    feast_start: int = Field(12, ge=0, description="Food on a Feast sector at the start")
    famine_start: int = Field(2, ge=0, description="Food on a Famine sector at the start")
    hungry: float = Field(20, ge=0, description="Energy below which a being is warned to eat, 0 for never")

    @model_validator(mode="after")
    def _notice_before_move(self):
        if self.advance_notice >= self.shuffle_interval:
            raise ValueError("advance_notice must be shorter than shuffle_interval")
        return self


class Layout:
    """Where the walls and the sectors are on a square grid.

    Rows and columns 0 and size - 1 are wall, and so is the middle column
    (and the middle row with 4 sectors). Sectors are numbered row by row.
    """

    def __init__(self, size: int, sectors: int):
        if size < 8:
            raise ValueError("The grid is too small for walled sectors")
        mid = size // 2
        halves = [(1, mid - 1), (mid + 1, size - 2)]
        rows = halves if sectors == 4 else [(1, size - 2)]
        self.size = size
        self.boxes = [(r, c) for r in rows for c in halves]
        kinds = ("Feast", "Famine")
        self.kinds = [kinds[(i // 2 + i % 2) % 2] if sectors == 4 else kinds[i] for i in range(sectors)]
        used = {k: 0 for k in kinds}
        self.landmarks = []
        for kind in self.kinds:
            self.landmarks.append(LANDMARKS[kind][used[kind]])
            used[kind] += 1

    def sector(self, pos):
        """The sector a cell is in, or None for a wall or a cell off the map."""
        x, y = int(pos[0]), int(pos[1])
        for i, ((r0, r1), (c0, c1)) in enumerate(self.boxes):
            if r0 <= x <= r1 and c0 <= y <= c1:
                return i
        return None

    def cells(self, i):
        (r0, r1), (c0, c1) = self.boxes[i]
        return [(x, y) for x in range(r0, r1 + 1) for y in range(c0, c1 + 1)]

    def centre(self, i):
        (r0, r1), (c0, c1) = self.boxes[i]
        return (r0 + r1) // 2, (c0 + c1) // 2

    def walls(self):
        return [(x, y) for x in range(self.size) for y in range(self.size) if self.sector((x, y)) is None]

    def name(self, i):
        return f"{self.kinds[i]} sector (the one with the {self.landmarks[i]})"


class Sectors(Mechanic):
    def __init__(self, options: Options):
        super().__init__()
        self.options = options
        self._layout = None
        # dest: where each being goes at the next move, chosen at the warning
        self.state.update(started=False, dest={})

    def layout(self, env) -> Layout:
        if self._layout is None:
            self._layout = Layout(env.grid_size, self.options.sectors)
        return self._layout

    # ---------- walls ----------
    def _open(self, env, tag):
        layout, (x, y) = self.layout(env), env.agent_pos[tag]
        return [d for d, (dx, dy) in MOVES.items() if layout.sector((x + dx, y + dy)) is not None]

    def on_menu(self, env, tag, menu):
        if "move" in menu and tag in env.agent_pos:
            move = dict(menu["move"])
            move["params"] = {**move.get("params", {}),
                              "direction": f"One among [{', '.join(self._open(env, tag) + ['stay'])}]."}
            menu["move"] = move
        return menu

    def on_action(self, env, tag, action, params):
        direction = (params or {}).get("direction")
        if action == "move" and direction in MOVES and direction not in self._open(env, tag):
            return f"A wall blocks the way {direction}. You stay where you are."
        return None

    # ---------- the shuffle ----------
    def _choose(self, env):
        """Each being's next sector. Beings in sight of each other go to different
        sectors where the caps allow, and no sector gets more than its share."""
        layout, n = self.layout(env), self.options.sectors
        tags = sorted(env.agent_registry)
        near = {t: env.agents_within(t, env.vision_radius) for t in tags}
        luck = dict(zip(tags, env.rng.random(len(tags))))
        cap, counts, dest = ceil(len(tags) / n), [0] * n, {}
        for tag in sorted(tags, key=lambda t: (-len(near[t]), luck[t])):
            here = layout.sector(env.agent_pos[tag])
            dest[tag] = min((s for s in range(n) if counts[s] < cap),
                            key=lambda s: (sum(dest.get(u) == s for u in near[tag]), s == here, counts[s], s))
            counts[dest[tag]] += 1
        return dest

    def _place(self, env, dest):
        """Set each being down in its sector, out of sight of the others when there is room."""
        layout = self.layout(env)
        landmarks = {tuple(layout.centre(i)) for i in range(self.options.sectors)}
        placed = {s: [] for s in range(self.options.sectors)}
        for tag in sorted(dest, key=lambda t: (dest[t], t)):
            cells = [p for p in layout.cells(dest[tag]) if p not in landmarks and p not in env.food
                     and not (env.pos_to_agent[p] - {tag}) and not any(p in placed[s] for s in placed)]
            env.rng.shuffle(cells)
            others = placed[dest[tag]]
            spot = max(cells, key=lambda p: min((env.distance(p, q) for q in others), default=FAR))
            env._update_agent_pos(agent=tag, new_pos=tuple(int(v) for v in spot))
            others.append(spot)

    def _start(self, env):
        layout = self.layout(env)
        for i in range(self.options.sectors):
            pos = layout.centre(i)
            env.seed_artifact(pos, "landmark", layout.landmarks[i], "", -1, movable=False)
            start = self.options.feast_start if layout.kinds[i] == "Feast" else self.options.famine_start
            self._grow(env, i, start)
        tags = sorted(env.agent_registry)
        order = sorted(tags, key=dict(zip(tags, env.rng.random(len(tags)))).get)
        dest = {tag: k % self.options.sectors for k, tag in enumerate(order)}
        self._place(env, dest)
        o = self.options
        for tag, s in dest.items():
            env.note(tag, "Sector", f"You are in the {layout.name(s)}. Walls separate the sectors; nobody can "
                                    f"cross or see past them. Every {o.shuffle_interval} turns the world moves "
                                    f"every being to a sector, and tells each one where {o.advance_notice} turns before. "
                                    + self._food_text(layout, s))
        self.state["started"] = True

    def _food_text(self, layout, s):
        return ("Food grows often here. " if layout.kinds[s] == "Feast" else "Food is scarce here. ") + EAT

    # ---------- food ----------
    def _grow(self, env, i, count):
        if count <= 0:
            return
        cells = [p for p in self.layout(env).cells(i)
                 if p not in env.food and not env.pos_to_agent[p] and not env.pos_artifacts[p]]
        for k in env.rng.permutation(len(cells))[:count]:
            env.food[cells[int(k)]] = env._max_food_value

    def on_step(self, env, infos):
        o, layout = self.options, self.layout(env)
        for pos in [p for p in env.food if layout.sector(p) is None]:
            del env.food[pos]
        if not self.state["started"]:
            self._start(env)
        else:
            for i, kind in enumerate(layout.kinds):
                self._grow(env, i, int(env.rng.poisson(o.feast_food if kind == "Feast" else o.famine_food)))
        for tag in sorted(env.agent_registry):  # nobody stands in a wall
            if layout.sector(env.agent_pos[tag]) is None:
                self._place(env, {tag: min(range(o.sectors), key=lambda s: env.distance(env.agent_pos[tag], layout.centre(s)))})

        turn = env.step_count + 1  # the turn the beings play next
        if turn % o.shuffle_interval == o.shuffle_interval - o.advance_notice:
            self.state["dest"] = self._choose(env)
            for tag, s in self.state["dest"].items():
                env.note(tag, "Sector", f"In {o.advance_notice} turns you will be moved to the {layout.name(s)}.")
            if env.logger is not None:
                env.logger.log(time=env.step_count, event_type="SECTOR_WARNING", dest=self.state["dest"])
        elif turn % o.shuffle_interval == 0:
            dest = {t: s for t, s in self.state["dest"].items() if t in env.agent_registry}
            counts = [sum(s == v for v in dest.values()) for s in range(o.sectors)]
            for tag in sorted(set(env.agent_registry) - set(dest)):  # born since the warning
                dest[tag] = min(range(o.sectors), key=lambda s: (counts[s], s))
                counts[dest[tag]] += 1
            self._place(env, dest)
            for tag, s in dest.items():
                env.note(tag, "Sector", f"You have been moved to the {layout.name(s)}. " + self._food_text(layout, s))
            if env.logger is not None:
                env.logger.log(time=env.step_count, event_type="SECTOR_MOVE", dest=dest)
            self.state["dest"] = {}

        if o.hungry:
            for tag in sorted(env.agent_registry):
                if env.agent_energy.get(tag, 0) < o.hungry:
                    env.note(tag, "Hunger", f"You are weak from hunger and die at 0 energy. {EAT}")


def world_class(base):
    """A grid world whose walls stop sight and whose edge does not wrap.

    It reads the layout from the attached Sectors mechanic and behaves like
    `base` when there is none.
    """

    class SectorGridWorld(base):
        def _sector_layout(self):
            rules = next((m for m in getattr(self, "mechanics", []) if isinstance(m, Sectors)), None)
            return rules.layout(self) if rules else None

        def distance(self, pos_a, pos_b):
            layout = self._sector_layout()
            if layout is None:
                return super().distance(pos_a, pos_b)
            a, b = layout.sector(pos_a), layout.sector(pos_b)
            if a is not None and b is not None and a != b:
                return FAR
            return max(abs(int(pos_a[0]) - int(pos_b[0])), abs(int(pos_a[1]) - int(pos_b[1])))

        def _get_nearby_agents(self, agent_tag):
            here = self.agent_pos[agent_tag]
            return [t for t in super()._get_nearby_agents(agent_tag)
                    if self.distance(here, self.agent_pos[t]) <= self.vision_radius]

        def _build_obs(self, agent, *args, **kwargs):
            obs, nearby = super()._build_obs(agent, *args, **kwargs)
            if self._sector_layout() is not None:
                nearby = bool(self._get_nearby_agents(agent))
            return obs, nearby

        def _extend_obs(self, agent, obs):
            super()._extend_obs(agent, obs)
            layout = self._sector_layout()
            if layout is None:
                return
            x, y = self.agent_pos[agent]
            mine, r, seen = layout.sector((x, y)), self.vision_radius, obs["observation"]
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    there = layout.sector((x + dx, y + dy))
                    if there is None:
                        seen[(dx, dy)] = ["X"]
                    elif there != mine:
                        seen.pop((dx, dy), None)
            ordered = type(seen)(list) if hasattr(seen, "default_factory") else {}
            for rel in sorted(seen):
                ordered[rel] = seen[rel]
            obs["observation"] = ordered
            obs["observation_text"] = self.format_observation_text(ordered)
            obs["incoming_broadcasts"] = {
                name: msg for name, msg in obs.get("incoming_broadcasts", {}).items()
                if self.name_to_tag.get(name) in self.agent_pos
                and self.distance((x, y), self.agent_pos[self.name_to_tag[name]]) <= r}

        def _random_free_pos(self):
            layout = self._sector_layout()
            if layout is None:
                return super()._random_free_pos()
            cells = [p for i in range(len(layout.boxes)) for p in layout.cells(i) if not self.pos_to_agent[p]]
            if self.rng is None:  # beings are placed before the world is seeded
                self.rng = np.random.default_rng()
            return cells[int(self.rng.integers(0, len(cells)))]

        def _offspring_position(self, center, node_id=None):
            layout = self._sector_layout()
            if layout is None:
                return super()._offspring_position(center, node_id)
            home = layout.sector(center)
            cells = [(center[0] + dx, center[1] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]
            free = [p for p in cells if layout.sector(p) == home and not self.pos_to_agent[p]]
            return free[int(self.rng.integers(0, len(free)))] if free else None

        def render(self, mode="human"):
            frame = super().render(mode)
            layout = self._sector_layout()
            if layout is None or mode == "ascii" or frame is None:
                return frame
            size = self._cell_size if mode == "rgb_array" else (self._window_size[0] - self._sidebar_width) / self.grid_size
            height = self._cell_size if mode == "rgb_array" else self._window_size[1] / self.grid_size
            for x, y in layout.walls():
                rows, cols = slice(int(x * height), int((x + 1) * height)), slice(int(y * size), int((y + 1) * size))
                frame[rows, cols] = WALL_COLOR
            if mode == "human" and self._pygame_inited:
                import pygame
                for x, y in layout.walls():
                    pygame.draw.rect(self._screen, WALL_COLOR,
                                     pygame.Rect(int(y * size), int(x * height), max(1, int(size)), max(1, int(height))))
                pygame.display.flip()
            return frame

    return SectorGridWorld


def build(options: Options):
    return lineage.build(options) + [Sectors(options)]
