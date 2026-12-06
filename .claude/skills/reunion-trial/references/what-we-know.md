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

## Lines of ideas that follow from this

1. **Mixed parents.** `mixed_parents` lets a being ask for a child only with someone from the other village. Family is what makes beings deal, and the calendar then parts the two parents. Needs room for children (`--max_agents` above `--init_agents`) and enough food that a parent who paid 25 lives to the next gathering.
2. **The harvest.** `harvest` gives one village most of the food while apart and moves it to the other village at each parting. With `meeting_food` off, the hungry village arrives at a gathering where nothing grows, next to beings with energy to spare. Tune it so the lean village arrives under 20 energy and alive.
3. **Both together**, once each is understood alone.
4. **One food area and short sight**, with no calendar: the pattern of `world_hou_fixes` on the newer engine (`--vision_radius 3` or `4`, one food zone, long lives).
5. **Longer lives** (`--agent_lifespan 300`), so a pair with a past is alive to meet again.
