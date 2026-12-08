"""Walled sectors, on top of the lineage rules.

Built so beings who have dealt with each other part for a long time and meet
again:

- A wall runs down the middle of the map, between the West and East sectors,
  and around the edge. Walls sit between cells: every cell is in a sector.
  Nobody walks or sees past a wall, and the map does not wrap. A being is told
  in one line where each wall in sight is ("Wall to the east at x=4.").
- The engine grows the food, in one patch around the centre of each sector
  (its food zones, set here from the grid size). The sectors differ only by
  name and by a landmark at that centre (a well, a cairn).
- The world keeps `history_strength`, a score for each pair of beings that
  grows when they give, steal, ask for a child or have one together. Every
  `shuffle_interval` turns it moves beings between sectors without warning:
  each sector sends the same number to the next, split off from the pairs with
  the most history, and the score starts again from 0. The beings sent trade
  places with those coming the other way; everyone else stays where they are.
- A being low on energy is told to eat, as in villages.

Walls that block sight need the world itself, which a mechanic cannot reach:
`world_class(base)` returns a grid world that keeps beings and their sight
inside their sector and draws the walls. run_hou_new_engine.py swaps it in.

Only `Layout` knows there are two sectors; the rest works for any number in a
cycle. Four quadrants would take a `sectors` option, a second line in
`Layout.sector`, two more names and landmarks, and tests.

Use it with `--scenario sectors --two_parent_spawn` (`make run-sectors`).
`--init_food` and `--food_spawn_rate` set how much food there is; any
`--food_zones` is replaced by the sector centres.
"""
from typing import Tuple

from pydantic import Field

import lineage
from terralingua.environment.artifact import Artifact, register_artifact_type
from terralingua.environment.mechanic import Mechanic

MOVES = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
NAMES = ("West", "East")
LANDMARKS = ("well", "cairn")
WALL_COLOR = (60, 60, 60)
EAT = "Step onto food to eat it."
FAR = 10 ** 6  # the distance between two beings on either side of a wall

# Points a deed adds to the history strength of the two beings in it.
CHILD, ASK, GIFT, THEFT = 5, 2, 2, 2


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
    shuffle_interval: int = Field(30, ge=2, description="Turns between moves of beings to another sector")
    movers: int = Field(0, ge=0, description="Beings each sector sends at a move, 0 for half of the smallest sector")
    # Off by default: in sectors_0_2 the note came on a third of all turns and hungry beings walked
    # (6 gifts, 1 theft); sectors_0_3 without it had 17 gifts and 4 thefts. The base worlds have no such note.
    hungry: float = Field(0, ge=0, description="Energy below which a being is warned to eat, 0 for never")


class Layout:
    """Where the sectors are on a square grid: West is columns 0 to size/2 - 1,
    East the rest, all rows. Walls lie between cells, on the sector borders
    and around the map. Rows grow downward ("up" is north), columns eastward.
    """

    def __init__(self, size: int):
        if size < 8:
            raise ValueError("The grid is too small for walled sectors")
        self.size, self.n = size, len(NAMES)
        mid = size // 2
        # (first row, last row, first column, last column) of each sector
        self.boxes = [(0, size - 1, 0, mid - 1), (0, size - 1, mid, size - 1)]

    def sector(self, pos):
        """The sector a cell is in, or None for a cell off the map."""
        x, y = int(pos[0]), int(pos[1])
        if not (0 <= x < self.size and 0 <= y < self.size):
            return None
        return int(y >= self.size // 2)

    def same(self, a, b):
        return self.sector(a) is not None and self.sector(a) == self.sector(b)

    def cells(self, i):
        r0, r1, c0, c1 = self.boxes[i]
        return [(x, y) for x in range(r0, r1 + 1) for y in range(c0, c1 + 1)]

    def centre(self, i):
        r0, r1, c0, c1 = self.boxes[i]
        return (r0 + r1) // 2, (c0 + c1) // 2

    def walls(self, pos, radius):
        """The walls around the sector of `pos` that a being there can see: each
        side, and how many cells lie between the being and the wall."""
        x, y = int(pos[0]), int(pos[1])
        r0, r1, c0, c1 = self.boxes[self.sector(pos)]
        out = [{"side": side, "after": after}
               for side, after in (("north", x - r0), ("south", r1 - x), ("west", y - c0), ("east", c1 - y))]
        return [w for w in out if w["after"] < radius]

    def lines(self):
        """Grid lines a wall lies on, as (rows, columns): line k is the top or left edge of cell k."""
        rows = sorted({k for r0, r1, _, _ in self.boxes for k in (r0, r1 + 1)})
        cols = sorted({k for _, _, c0, c1 in self.boxes for k in (c0, c1 + 1)})
        return rows, cols

    def name(self, i):
        return f"{NAMES[i]} sector (the one with the {LANDMARKS[i]})"


def wall_text(walls):
    """One line per wall, in the x and y a being reads its sight in (x east, y north)."""
    sign = {"east": ("x", 1), "west": ("x", -1), "north": ("y", 1), "south": ("y", -1)}
    return "\n".join(f"Wall to the {w['side']} at {sign[w['side']][0]}={sign[w['side']][1] * (w['after'] + 1)}."
                     for w in walls)


class Sectors(Mechanic):
    def __init__(self, options: Options):
        super().__init__()
        self.options = options
        self._layout = None
        # history_strength: points per pair of beings, keyed by both tags, since the last move.
        # arrived: the turn each being came to its sector.
        self.state.update(started=False, history_strength={}, arrived={})

    def layout(self, env) -> Layout:
        if self._layout is None:
            self._layout = Layout(env.grid_size)
        return self._layout

    # ---------- walls ----------
    def _open(self, env, tag):
        layout, (x, y) = self.layout(env), env.agent_pos[tag]
        return [d for d, (dx, dy) in MOVES.items() if layout.same((x, y), (x + dx, y + dy))]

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

    # ---------- history strength ----------
    def strength(self, a, b):
        return self.state["history_strength"].get(a, {}).get(b, 0)

    def _add(self, a, b, points):
        if a == b:
            return
        table = self.state["history_strength"]
        for x, y in ((a, b), (b, a)):
            table.setdefault(x, {})[y] = table.get(x, {}).get(y, 0) + points

    def _record(self, env, infos):
        """Add this turn's deeds to the table."""
        for giver, receiver, kind in env.transfers:
            if kind in ("give", "take"):
                self._add(giver, receiver, GIFT if kind == "give" else THEFT)
        for tag, info in infos.items():
            spawn = (info or {}).get("spawn") or {}
            if spawn.get("status") == "successful" and spawn.get("parent_b_tag"):
                parents, child = (tag, spawn["parent_b_tag"]), spawn["child_tag"]
                self._add(*parents, CHILD)
                for parent in parents:
                    self._add(parent, child, CHILD)
        family = next((m for m in env.mechanics if isinstance(m, lineage.Lineage)), None)
        for asker, (partner, step) in (family.state.get("asks", {}) if family else {}).items():
            if step == env.step_count:  # asked this turn
                self._add(asker, partner, ASK)
        alive, arrived = set(env.agent_registry), self.state["arrived"]
        self.state["history_strength"] = {a: {b: v for b, v in row.items() if b in alive}
                                          for a, row in self.state["history_strength"].items() if a in alive}
        self.state["arrived"] = {t: arrived.get(t, env.step_count) for t in sorted(alive)}  # the newborn arrive now

    # ---------- the move ----------
    def _order(self, members):
        """The beings of one sector, in the order they should leave: one of each pair
        with the most history first, then the rest, those who have been here longest first."""
        arrived, first, staying = self.state["arrived"], [], set()
        total = {t: sum(self.strength(t, u) for u in members) for t in members}
        pairs = sorted(((self.strength(a, b), a, b) for i, a in enumerate(members) for b in members[i + 1:]
                        if self.strength(a, b) > 0), key=lambda p: (-p[0], p[1], p[2]))
        for _, a, b in pairs:
            if {a, b} & (set(first) | staying):
                continue
            mover, stayer = sorted((a, b), key=lambda t: (-total[t], arrived.get(t, 0), t))
            first.append(mover)
            staying.add(stayer)
        by_time = lambda t: (arrived.get(t, 0), t)
        rest = sorted((t for t in members if t not in first and t not in staying), key=by_time)
        return first + rest + sorted(staying, key=by_time)

    def _choose(self, env):
        """Each being's next sector. Every sector sends `k` beings to the next one in
        the cycle, and the larger sectors send a few more so the sizes even out."""
        layout = self.layout(env)
        n = layout.n
        members = [sorted(t for t in env.agent_registry if layout.sector(env.agent_pos[t]) == i) for i in range(n)]
        sizes = [len(m) for m in members]
        k = self.options.movers or (max(1, min(sizes) // 2) if min(sizes) else 0)
        k = min([k] + sizes)
        # Sizes after the move: as now if already even, else as even as they can be.
        biggest = sorted(range(n), key=lambda i: (-sizes[i], i))
        target = sizes if max(sizes) - min(sizes) <= 1 else \
            [sum(sizes) // n + (biggest.index(i) < sum(sizes) % n) for i in range(n)]
        # Sector i sends sent[i] to sector i + 1, so its size changes by sent[i - 1] - sent[i].
        sent = [sum(sizes[j] - target[j] for j in range(i + 1)) for i in range(n)]
        sent = [s + k - min(sent) for s in sent]
        dest = {}
        for i in range(n):
            leaving = self._order(members[i])[:sent[i]]
            for tag in members[i]:
                dest[tag] = (i + 1) % n if tag in leaving else i
        return dest

    def _move(self, env):
        layout = self.layout(env)
        here = {t: layout.sector(env.agent_pos[t]) for t in env.agent_registry}
        pairs = sorted(((a, b, v) for a, row in self.state["history_strength"].items() for b, v in row.items()
                        if a < b and v > 0), key=lambda p: -p[2])
        dest = self._choose(env)
        moved = sorted(t for t in dest if dest[t] != here[t])
        self._swap(env, moved, dest, here)
        for tag in moved:
            self.state["arrived"][tag] = env.step_count
        for tag, s in dest.items():
            text = (f"You have been moved to the {layout.name(s)}." if tag in moved else
                    f"You stay in the {layout.name(s)}. Some beings left and others arrived.")
            env.note(tag, "Sector", text)
        if env.logger is not None:
            env.logger.log(time=env.step_count, event_type="SECTOR_MOVE", dest=dest, moved=moved,
                           history_strength=[[a, b, v] for a, b, v in pairs])
        self.state["history_strength"] = {}

    def _swap(self, env, moved, dest, here):
        """Only the movers move. Each takes the spot of a being that left its new sector,
        so they trade places. A sector that takes in more than it sent puts the rest on
        the free cells nearest those spots (or nearest its landmark, if nobody left)."""
        layout = self.layout(env)
        left = {s: [tuple(env.agent_pos[t]) for t in moved if here[t] == s] for s in range(layout.n)}
        landmarks = {layout.centre(i) for i in range(layout.n)}
        staying = {tuple(env.agent_pos[t]) for t in env.agent_registry if t not in moved}
        new = {}
        for s in range(layout.n):
            anchors = left[s] or [layout.centre(s)]
            for j, tag in enumerate(t for t in moved if dest[t] == s):
                if j < len(left[s]):
                    new[tag] = left[s][j]
                    continue
                anchor, taken = anchors[j % len(anchors)], staying | set(new.values()) | landmarks
                new[tag] = min((p for p in layout.cells(s) if p not in taken and p not in env.food),
                               key=lambda p: (env.distance(p, anchor), p))
        for tag, pos in new.items():
            env._update_agent_pos(agent=tag, new_pos=tuple(int(v) for v in pos))

    def _start(self, env):
        layout, o = self.layout(env), self.options
        for i in range(layout.n):
            env.seed_artifact(layout.centre(i), "landmark", LANDMARKS[i], "", -1, movable=False)
        # Beings start where the engine set them down, at random as in the base worlds. If the
        # sectors differ by more than 1, the extras from the bigger one go to random free cells
        # of the other.
        tags = sorted(env.agent_registry)
        order = sorted(tags, key=dict(zip(tags, env.rng.random(len(tags)))).get)
        members = [[t for t in order if layout.sector(env.agent_pos[t]) == i] for i in range(layout.n)]
        rank = sorted(range(layout.n), key=lambda i: (-len(members[i]), i))
        big, small = rank[0], rank[-1]  # with four sectors again, this would need a loop
        landmarks = {layout.centre(i) for i in range(layout.n)}
        for tag in members[big][:(len(members[big]) - len(members[small])) // 2]:
            taken = {tuple(env.agent_pos[t]) for t in tags} | landmarks
            free = [p for p in layout.cells(small) if p not in taken and p not in env.food]
            env._update_agent_pos(agent=tag, new_pos=tuple(int(v) for v in free[int(env.rng.integers(0, len(free)))]))
        for tag in tags:
            s = layout.sector(env.agent_pos[tag])
            self.state["arrived"][tag] = env.step_count
            env.note(tag, "Sector", f"You are in the {layout.name(s)}. Walls separate the sectors; nobody can "
                                    f"cross or see past them. Every {o.shuffle_interval} turns the world moves "
                                    f"some beings to another sector. {EAT}")
        self.state["started"] = True

    def on_step(self, env, infos):
        o = self.options
        if not self.state["started"]:
            self._start(env)
        self._record(env, infos)
        if (env.step_count + 1) % o.shuffle_interval == 0:  # the turn the beings play next
            self._move(env)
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
            if not layout.same(pos_a, pos_b):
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
            r, seen = self.vision_radius, obs["observation"]
            for rel in [rel for rel in seen if not layout.same((x, y), (x + rel[0], y + rel[1]))]:
                del seen[rel]  # past a wall, or past the edge where the engine would wrap
            obs["observation_text"] = self.format_observation_text(seen)
            obs["walls"] = layout.walls((x, y), r)
            obs["incoming_broadcasts"] = {
                name: msg for name, msg in obs.get("incoming_broadcasts", {}).items()
                if self.name_to_tag.get(name) in self.agent_pos
                and self.distance((x, y), self.agent_pos[self.name_to_tag[name]]) <= r}

        def _extra_observation_sections(self, agent, obs):
            return super()._extra_observation_sections(agent, obs) + [wall_text(obs.get("walls") or [])]

        def _get_food_distribution(self):
            layout = self._sector_layout()
            if layout is not None:  # one food patch at the centre of each sector, whatever the grid size
                self.food_zones = [layout.centre(i) for i in range(layout.n)]
                self._food_zone_centers = None
            return super()._get_food_distribution()

        def _offspring_position(self, center, node_id=None):
            layout = self._sector_layout()
            if layout is None:
                return super()._offspring_position(center, node_id)
            cells = [(center[0] + dx, center[1] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]
            free = [p for p in cells if layout.same(center, p) and not self.pos_to_agent[p]]
            return free[int(self.rng.integers(0, len(free)))] if free else None

        def render(self, mode="human"):
            frame = super().render(mode)
            layout = self._sector_layout()
            if layout is None or mode != "rgb_array" or frame is None:
                return frame
            cell, rows, cols = self._cell_size, *layout.lines()
            end = layout.size * cell
            for k in rows:
                frame[max(0, k * cell - 2):k * cell + 2, :end] = WALL_COLOR
            for k in cols:
                frame[:end, max(0, k * cell - 2):k * cell + 2] = WALL_COLOR
            return frame

    return SectorGridWorld


def build(options: Options):
    return lineage.build(options) + [Sectors(options)]
