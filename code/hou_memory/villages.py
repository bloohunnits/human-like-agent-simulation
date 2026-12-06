"""Two villages and a meeting ground, on top of the lineage rules.

The worlds so far shrink to two or three beings who never part, so nobody
comes back after a long time away. This one is built to make that happen:

- Each being belongs to one of two villages. The two home grounds are out of
  sight of each other and of the meeting ground between them.
- A calendar moves everyone. For a gathering the world sets both villages
  down at the meeting ground. When it ends, the world sets each village down
  on its own home ground. Food grows only where the beings are.
- So the villages live apart for a stretch, meet, and part again. Each
  gathering brings back beings last seen dozens of turns ago.

The world carries the beings because telling them to walk did not work. With
directions only, beings stood beside food "monitoring" it until five of eight
starved, and in a second try most stayed at the meeting ground to "coordinate"
while the food grew elsewhere. So each note also says to step onto food to eat
it, and a being low on energy is warned every turn.

A being that strays from its ground is set back on it. The map wraps around,
and in the first full run a being that kept walking west from the west
village reached the east one, which undid the second parting.

Each being has its own spot on a ground, so they are not set down on top of
each other. The first beings start at a gathering. A child joins the village
of the being nearest to it at birth.

Three more settings, all off unless asked for, to give the beings who part
a reason to deal with each other first (docs/REUNION_TRIALS.md):

- `meeting_food` off: no food grows at a gathering, so a hungry being there
  can only get energy from another being.
- `harvest`: while apart, the village in season gets more of the food. The
  season moves to the other village at each parting, so one village arrives
  at a gathering fed and the other hungry, and next time it is the other way.
- `mixed_parents`: a child needs parents from different villages, so the two
  beings who ask each other for a child are parted by the calendar.
- `pairs`: a gathering is in fixed pairs. The first west being is paired with
  the first east being, and so on. At each gathering a pair is set down on its
  own small ground, out of sight of the other pairs and of both homes, so a
  return is one being coming back. A being whose partner died gets a new one
  at the next gathering, from those of the other village with no partner. A
  being left over stays home.
  Sight counts the largest of the two offsets, so a ground at x 8 or 40 is 16
  columns from the homes at x 24: 6 of stray at home, 3 on a pair ground and
  6 of sight leave a free column. The pair grounds are 16 or more apart.

Use it with `--scenario villages --two_parent_spawn` and `--food_zones` set to
the meeting ground (`make run-villages`).
"""
from typing import Literal


from pydantic import Field

import lineage
from terralingua.environment.mechanic import Mechanic

NAMES = ("west", "east")
SPOTS = ((-2, -2), (-2, 2), (2, -2), (2, 2), (-3, 0), (3, 0), (0, -3), (0, 3))
EAT = "Step onto food to eat it."
PAIR_STRAY = 3  # a pair ground is small, so that pairs stay out of sight of each other


class Options(lineage.Options):
    homes: list[tuple[int, int]] = Field([(24, 10), (24, 38)], min_length=2, max_length=2,
                                         description="The two home grounds, west then east")
    meeting: tuple[int, int] = Field((24, 24), description="The meeting ground")
    together: int = Field(15, ge=1, description="Turns a gathering lasts")
    apart: int = Field(40, ge=1, description="Turns between gatherings")
    hungry: float = Field(20, ge=0, description="Energy below which a being is warned to eat, 0 for never")
    stray: int = Field(6, ge=1, description="A being farther than this from the middle of its ground is set back on it")
    first: Literal["together", "apart"] = Field("together", description="Whether the world starts at a gathering or apart")
    meeting_food: bool = Field(True, description="Food grows at the meeting ground during a gathering")
    harvest: tuple[int, int] = Field((1, 1), description="While apart, pieces of food the village in season gets for each "
                                                         "piece the other gets. The season moves at each parting")
    mixed_parents: bool = Field(False, description="A child needs parents from different villages")
    pairs: bool = Field(False, description="A gathering is in fixed pairs across the villages, each on its own ground")
    pair_grounds: list[tuple[int, int]] = Field([(8, 10), (40, 10), (8, 38), (40, 38)],
                                                description="The pair grounds, out of sight of each other and of the homes")


class Villages(Mechanic):
    def __init__(self, options: Options):
        super().__init__()
        self.options = options
        self.state.update(home={}, phase=None, spawn_rate=None, pairs=None)

    def _clock(self, step):
        """A world that starts apart is a world that starts just after a gathering."""
        return step + (self.options.together if self.options.first == "apart" else 0)

    def _phase(self, step):
        o = self.options
        turn = self._clock(step) % (o.together + o.apart)
        return ("together", o.together - turn) if turn < o.together else ("apart", o.together + o.apart - turn)

    def _season(self, step):
        """The village whose home ground has the harvest."""
        return (self._clock(step) // (self.options.together + self.options.apart)) % 2

    def _zones(self, step, phase):
        """Where food grows. A ground listed twice gets twice the food."""
        o = self.options
        if phase == "together":
            return [tuple(g) for g in o.pair_grounds[:len(self.state["pairs"])]] if o.pairs else [tuple(o.meeting)]
        if o.harvest[0] == o.harvest[1]:
            return [tuple(h) for h in o.homes]
        rich = self._season(step)
        return [tuple(o.homes[rich])] * o.harvest[0] + [tuple(o.homes[1 - rich])] * o.harvest[1]

    def _food_note(self, village, step, phase, here=True):
        o = self.options
        if phase == "together":
            grows = "Food grows here." if o.pairs else "Food grows only here."
            return f"{grows} {EAT}" if o.meeting_food and here else "No food grows here."
        if o.harvest[0] == o.harvest[1]:
            return f"Food grows only here. {EAT}"
        rich = NAMES[self._season(step)]
        if village == rich:
            return f"The harvest is at your village this time. {EAT}"
        return (f"The harvest is at the {rich} village this time. "
                + ("No food grows at yours." if not o.harvest[1] else f"Little food grows at yours. {EAT}"))

    def on_menu(self, env, tag, menu):
        home = self.state["home"]
        if self.options.mixed_parents and "spawn" in menu:
            partner = menu["spawn"]["params"]["partner"]
            others = [home.get(env.name_to_tag.get(n)) for n in partner["choices"]]
            # On the first turn nobody has a village yet, so nobody can ask
            partner["choices"] = [n for n, v in zip(partner["choices"], others) if tag in home and v is not None and v != home[tag]]
            partner["description"] = "Name of the nearby being from the other village you want to have a child with."
            if not partner["choices"]:
                menu.pop("spawn")
        return menu

    def _pair(self, env, tag):
        """The number of the being's pair and its partner, while the partner is alive."""
        for i, pair in enumerate(self.state["pairs"] or []):
            if tag in pair:
                partner = pair[1 - pair.index(tag)]
                return (i, partner) if partner in env.agent_registry else None
        return None

    def _mend(self, env):
        """A being whose partner died gets a new one, from those of the other village with no partner."""
        home, pairs = self.state["home"], self.state["pairs"]
        whole = [all(t in env.agent_registry for t in pair) for pair in pairs]
        paired = {t for pair, ok in zip(pairs, whole) if ok for t in pair}
        free = ([t for t in home if t in env.agent_registry and home[t] == v and t not in paired] for v in (0, 1))
        new = [list(pair) for pair in zip(*free)]
        for i, ok in enumerate(whole):
            if new and not ok:
                pairs[i] = new.pop(0)
        pairs.extend(new[:len(self.options.pair_grounds) - len(pairs)])

    def _ground(self, env, tag, phase):
        o = self.options
        if phase == "together" and o.pairs:
            pair = self._pair(env, tag)
            return tuple(o.pair_grounds[pair[0]] if pair else o.homes[self.state["home"][tag]])
        return tuple(o.meeting if phase == "together" else o.homes[self.state["home"][tag]])

    def _set_down(self, env, tag, phase):
        """Move the being to the free cell nearest its own spot on the ground where its food grows."""
        home = self.state["home"]
        x, y = self._ground(env, tag, phase)
        sx, sy = SPOTS[list(home).index(tag) % len(SPOTS)]
        if phase == "together" and self._pair(env, tag):
            sx, sy = (-1, 0) if home[tag] == 0 else (1, 0)  # close to the middle of a small ground
        cells = (env.wrap_xy(x + sx + dx, y + sy + dy) for dx, dy in sorted(
            ((dx, dy) for dx in range(-3, 4) for dy in range(-3, 4)), key=lambda d: (max(abs(d[0]), abs(d[1])), d)))
        env._update_agent_pos(agent=tag, new_pos=next(p for p in cells if not env.pos_to_agent[p] - {tag}))

    def _join(self, env, tag):
        """A child takes the village of the nearest being. Anyone else evens the villages out."""
        home, known = self.state["home"], [t for t in env.agent_registry if t in self.state["home"]]
        if "_" in tag and known:
            home[tag] = home[min(known, key=lambda t: (env.distance(env.agent_pos[tag], env.agent_pos[t]), t))]
        else:
            home[tag] = min((0, 1), key=lambda v: sum(home[t] == v for t in known))

    def on_step(self, env, infos):
        o, home = self.options, self.state["home"]
        step = env.step_count + 1
        phase, left = self._phase(step)
        turned = phase != self.state["phase"]
        new = sorted(t for t in env.agent_registry if t not in home)
        for tag in new:
            self._join(env, tag)
        if o.pairs and self.state["pairs"] is None:  # fixed once, from the first beings
            west, east = ([t for t in home if home[t] == v] for v in (0, 1))
            self.state["pairs"] = [list(p) for p in zip(west, east)][:len(o.pair_grounds)]
        if o.pairs and turned and phase == "together":
            self._mend(env)
        started = self.state["phase"] is None
        if turned:
            if self.state["phase"]:
                env.food.clear()  # the old grounds go bare
            self.state["phase"] = phase
        if self.state["spawn_rate"] is None:
            self.state["spawn_rate"] = env._food_spawn_rate
        env._food_spawn_rate = 0 if phase == "together" and not o.meeting_food else self.state["spawn_rate"]
        zones = self._zones(step, phase)
        if [tuple(z) for z in env._food_zone_centers or []] != zones:
            env._food_zone_centers, env.food_distribution, env._spawn_dist_flat = zones, None, None
        for tag in sorted(env.agent_registry):
            village = NAMES[home[tag]]
            ground = self._ground(env, tag, phase)
            pair = self._pair(env, tag) if o.pairs and phase == "together" else None
            stray = PAIR_STRAY if pair else o.stray
            if turned or (tag in new and "_" not in tag):
                self._set_down(env, tag, phase)
                if pair:
                    text = (f"A gathering has begun. For {left} turns you are with {env.agent_names[pair[1]]} of the "
                            f"{NAMES[home[pair[1]]]} village, away from everyone else. {self._food_note(village, step, phase)}")
                elif phase == "together" and o.pairs:
                    text = (f"A gathering has begun elsewhere. You have no partner, so for {left} turns you stay on "
                            f"your home ground. {self._food_note(village, step, phase, here=False)}")
                elif phase == "together":
                    text = (f"A gathering has begun. Both villages are now at the meeting ground for {left} turns. "
                            f"Your village is the {village} one. {self._food_note(village, step, phase)}")
                elif started:
                    text = (f"There are two villages, each on its own home ground, out of sight of the other. Yours is the "
                            f"{village} village. In {left} turns both meet at a gathering. {self._food_note(village, step, phase)}")
                else:
                    text = (f"The gathering is over. Each village is now back on its own home ground for {left} turns, "
                            f"out of sight of the other. Yours is the {village} village. {self._food_note(village, step, phase)}")
                env.note(tag, "Season", text)
            elif tag in new:
                env.note(tag, "Season", f"Your village is the {village} one.")
            elif env.distance(env.agent_pos[tag], ground) > stray:
                self._set_down(env, tag, phase)
                where = ("your pair's ground" if pair else "the meeting ground" if phase == "together" and not o.pairs
                         else "your home ground")
                note = self._food_note(village, step, phase, here=ground in zones)
                env.note(tag, "Season", f"You strayed too far and are back on {where}. {note}")
            if o.hungry and env.agent_energy.get(tag, 0) < o.hungry:
                grows = env._food_spawn_rate and ground in zones
                env.note(tag, "Hunger", "You are weak from hunger and die at 0 energy." + (f" {EAT}" if grows else ""))


class OtherVillage(Mechanic):
    """Refuses a child between two beings of one village. It goes before the
    lineage rules, because the first rule to answer an action wins."""

    def __init__(self, villages: Villages):
        super().__init__()
        self.villages = villages

    def on_action(self, env, tag, action, params):
        home = self.villages.state["home"]
        partner = env.name_to_tag.get((params or {}).get("partner") or "")
        if action == "spawn" and (tag not in home or partner not in home or home[tag] == home[partner]):
            return "A child needs parents from different villages."
        return None


def build(options: Options):
    villages = Villages(options)
    return ([OtherVillage(villages)] if options.mixed_parents else []) + lineage.build(options) + [villages]
