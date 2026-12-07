# What we already know about getting reunions

From 30 full worlds and about 10 deleted tries. The long version is `docs/WORLD_LOG.md` (every world) and `docs/TIMELINE.md` (every step).

## The problem in one line

Beings who deal with each other stay together, and the beings who come back are strangers. We got worlds with dealing and worlds with returns, and never both.

## What makes beings deal

- **Hunger.** The busy worlds are busy because beings are under 20 energy on a quarter of their turns. With plenty of food nobody gives or steals (`villages_1`: 1 gift in 180 turns).
- **Family.** Of 201 gifts in the three busiest worlds, 95 went to a child. Child requests are common when a being can pay 25: 27 to 49 a world.
- **A bigger model.** `gpt-5-nano` only steps. `gpt-5-mini` makes deals, apologizes and promises to repay, but rarely gives to a stranger.
- **Someone in sight.** On a 50 by 50 map with sight 3, someone was in view on 18 turns in 100. On 25 by 25 with sight 6 it was 86, and gifts and thefts went from 5 to 55 a world.
- **A gift needs a giver with spare energy and a receiver in need, in sight of each other.** When everyone is equally fed or equally starving there are thefts or nothing.

## What makes beings part and return

- **A calendar that carries them.** Two villages and a meeting ground (`--scenario villages`). The world sets beings down at the gathering and back home. 88 and 72 returns a world. Telling beings to walk there did not work.
- **Two food areas** out of sight of each other did not work: 4 returns.
- **Circling one food area.** One quiet older world (`world_hou_fixes`) has 26 returns with a past: two pairs traded gifts in the first turns and kept meeting every 22 to 25 turns around one food area. It was too quiet to grade (busy 1.9).

## Why the villages had returns and no past

- `villages_1` (plenty of food, lives of 400 turns): all 8 lived, 88 returns, 1 gift. Beings set down on food never go hungry.
- `villages_2` (the busy settings: food worth 8, one piece a turn, lives of 100, 10 turns together and 30 apart): 72 returns, 21 thefts, 12 child requests, 3 gifts, 11 pairs who dealt, and **0 returns with a past**. The pairs who dealt were in the same village, or dead before the next gathering. 13 alive at turn 40, 5 at 80, 2 at 160.
- Half the food in `villages_1`: still no gift and no theft by turn 71.

So the open question is narrow: **get two beings from different villages to deal at a gathering, and keep both alive until the next one.**

## Things that broke worlds

- **Too little food.** Food worth 5: 4 of 10 left by turn 89, 13 thefts, 1 gift. Food worth 8 with one piece a turn is the edge.
- **Lives of 100 turns.** Everyone dies near turn 100. Mixed starting ages (`--stagger-ages 0.5`) spread it out, and worlds still shrink to 2 or 3 by turn 150.
- **A child costs each parent 25.** A parent who pays and then meets a lean stretch starves. In `villages_2` there were 5 births by turn 31 and none after.
- **Hints.** A hint to keep messages short gave 1,212 one-word messages of 1,219. Notes about where food grows made beings stand next to it.
- **The map wraps.** A being that walked west from the west village reached the east one. The villages now set a stray back (`stray`).
- **Luck.** The same settings gave a world with 3 gifts and a world with 104. One good trial is a lead. Two is a result.

## What the first round of trials added (December 5, 12 trials, $4.44)

Read the notes in `docs/REUNION_TRIALS.md` for each one. In short:

- **Mixed parents works when a pair asks.** `try_exo_3`: one pair from different villages asked on turns 1 and 2, parted, and each saw the other again at turn 32 with the request on record. Those are the first returns with a past in a village world. One lasting pair gives 2 at every gathering.
- **Asking is a coin toss when food is plenty.** With lives of 400 turns nobody asked (`try_exo_1`). With lives of 100, one pair asked in one world and none in the next (`try_exo_3`, `try_exo_4`). Those worlds were quiet (busy 1.2 and 2.5), so they could not be graded anyway.
- **Hunger alone does not start deals.** `try_harvest_2` and `_3`: the lean village got down to 11 energy next to fed beings and nobody gave or took.
- **Fed beings give when they are told who is weak.** `try_harvest_4`, the same world with `weak` 25: 12 gifts, 7 pairs, 2 of the gifts from a west being to an east being at the gathering, all 8 alive. One trial, so a lead. It hit its cost cap 5 turns before the second gathering.
- **Busy and a return with a past can share a world.** `try_orbit_2` (no calendar, one food area, sight 3, lives of 300): busy 28.6, 69 gifts, 14 pairs, 2 returns with a past at turn 46. Children make it busy, and they also took it to 13 beings, starved 5 and used up the cost cap by turn 49.
- **No room for children, no life.** `try_orbit_3` (`--max_agents` equal to `--init_agents`): 26 turns of nothing.
- **Cost.** A trial costs about $0.0014 for each being on each turn: 8 beings for 70 turns is about $0.80. Three trials hit the $0.70 cap just before the turn that mattered. Work out the cost first and set the calendar so the deciding turn fits.

## What the second round added (December 5, 6 trials, $2.83)

- **The harvest with `weak` 25 is the first setting that works.** `try_harvest_5` (start apart, all the food at one village, a 12-turn gathering where nothing grows, 24 turns apart, `weak` 25): **14 returns with a past at the second gathering, all 8 alive, busy 15.1**, in 68 turns for $0.82. The 14 are 7 pairs counted both ways, every pair across villages. Each past is a gift from a fed west being to a weak east being on turns 25 to 29. At the second gathering the west came in weak and got gifts back. The best any busy full world had was 4 in 300 turns.
- **Adding mixed parents to it gave more asks and fewer pairs.** `try_harvest_6`: 8 child requests, all across villages, 3 births, 10 returns with a past. Paying for children starved 2 of the 4 east beings.
- **Being told time is short does not make beings ask** (`try_exo_5`, `old_age` 120: no asks). In four mixed-parent worlds with plenty of food and lives of 100, two had one asking pair and two had none. Mixed parents is a helper for a world that is already busy. It does not drive one.
- **One food area has nothing that parts beings.** Twice the food: nobody hungry, nobody asks, one pair (`try_orbit_5`). Food worth 12: families and gifts are back, each family stays in sight of itself, no returns at all (`try_orbit_6`). The 2 returns with a past in `try_orbit_2` look like luck.
- **`--food_spawn_rate` takes whole numbers only.** To give a little more food, raise `--food-value`.

- **The memory did not use those returns, and the reason was the world.** By replay, at the 14 returns with a past in `try_harvest_5` the `returning` formula brought back the memory of the gift 0 times. All 8 beings met at once, so each being saw four others come back together, every memory of the gathering named everyone, and the return read like the turns just before it. See the third round.

Still open: whether the pasts in `try_harvest_5` carry to a third gathering (turn 96), and whether a second world with the same settings does the same. One good trial is a lead.

## What the third round added (December 5, 1 trial, $0.68, and three free checks)

- **A return has to be one being coming back.** `try_pairs_1` is the harvest world with `pairs` on: at a gathering each being is alone with one fixed partner from the other village. Every fed being gave to its partner. At the second gathering there were 6 returns with a past, each to the same partner. By replay, a memory from the last time with that partner came back at 1 of 6 with no links, 1 of 6 with chained and **5 of 6 with `returning`**. In the harvest worlds without pairs it was 0 of 24.
- **Why pairs work.** A memory of a pair gathering is 40 to 90 words and names one being. A memory of a full gathering was 150 to 330 words and named up to seven, so the link from any one of them was split over a dozen memories.
- **`returning` brings back the last turn together, not the deal.** It showed turn 35, the parting words. The gift was on turns 24 to 31. ACT-R brought back the gift turn at 4 of 6.
- **The card builder only finds returns in a world like this.** Under `returning` it finds 9 moments in `try_pairs_1` and 5 are the returns. In the two harvest worlds it found 10 and none was a return.
- **Storing each deal as its own short memory did not fix the full gatherings** (3 of 14 and 0 of 10, and the hits were short memories filling leftover room). A link adds about 0.2 to a score and look-alike recent turns score 0.7 to 0.8.
- **A return only matters when the past bears on the choice now.** Reading the 24 returns of the harvest worlds, the old gift helped more than the memory shown in 0, and it was unclear in 8. Everyone was busy with a dispute the gift had nothing to do with. In pairs the partner is the whole scene.
- **The game tells a being about one gift a turn.** When several beings give to one being on the same turn, only the last is in its feedback (`base_env.py`, in the engine we do not change). Pairs avoid this.
- **Returns to things are not counted.** `try_harvest_5` had 35 returns to notes, 5 by the being that wrote the note. Under `returning` there, 22 of 28 memories picked only because of a link came through a note.

**The first full pairs world** (`pairs_returning_1`, 180 turns, `returning` live, $1.60): 18 returns with a past, a memory of the partner shown at 13 of 18 with `returning` and 7 of 18 with no links. Five of eight beings starved (the lean village gets no food for 48 turns in a row (a gathering, the lean stretch, then the next gathering)), so the last gathering had no pair with a past. Next: hunger that weakens and does not kill.

**The setting that works for a full world** (`pairs_returning_3`, 180 turns, $1.86, all 8 alive, 32 returns with a past, 94 gifts): `--villages --memory-condition returning --food-value 12` with `--scenario_options '{"first":"apart","together":12,"apart":24,"harvest":[1,0],"meeting_food":false,"weak":25,"weak_on_sight":true,"pairs":true}'`. By replay a memory of the partner was shown at 22 of 32 returns with `returning`, 6 with no links.

**Do not raise `weak` without `weak_on_sight`.** A being is announced as weak only on the turn it drops under the bar. With the bar at 35 that happened at home, the partners were never told, and nobody gave (`pairs_returning_2`, stopped at turn 37).

## Lines of ideas that follow from this

1. **Mixed parents.** `mixed_parents` lets a being ask for a child only with someone from the other village. Family is what makes beings deal, and the calendar then parts the two parents. Needs room for children (`--max_agents` above `--init_agents`) and enough food that a parent who paid 25 lives to the next gathering.
2. **The harvest.** `harvest` gives one village most of the food while apart and moves it to the other village at each parting. With `meeting_food` off, the hungry village arrives at a gathering where nothing grows, next to beings with energy to spare. Tune it so the lean village arrives under 20 energy and alive.
3. **Both together**, once each is understood alone.
4. **One food area and short sight**, with no calendar: the pattern of `world_hou_fixes` on the newer engine (`--vision_radius 3` or `4`, one food zone, long lives).
5. **Longer lives** (`--agent_lifespan 300`), so a pair with a past is alive to meet again.
6. **Pairs.** `pairs` stages each gathering as one partner at a time. Next shapes of the same idea: partners that change each gathering, one visitor sent to the other village, or a wall between two halves of the map that opens on a calendar.
