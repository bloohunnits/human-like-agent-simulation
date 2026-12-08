# The sectors world

## The premise

The claim under test is that a memory linked to someone a being sees again helps more than the recent memory it replaces. That needs worlds where beings deal with each other, part for a long time, and then meet again. Earlier worlds did one or the other, not both:

- The base worlds (`returning_1`, `returning_2`) were busy, with gifts, thefts and children. But the beings who dealt with each other were families, and families stayed together. They had 6 and 12 returns, and only 2 of those were between beings with a past.
- The village worlds (`villages_1`, `villages_2`) made beings part and return on a calendar, with 88 and 72 returns. But they were quiet (busy 0.1 and 3.6), so almost no return was between beings with a past.

Sectors tries to do both. The rules are in `code/hou_memory/sectors.py` and the settings are `SECTOR_SIM_ARGS` in `code/__main__.py`.

- **Two walled sectors.** A wall runs down the middle of a 32 by 32 map, between the West and East sectors, and around the edge. Walls lie between cells. Nobody walks or sees past a wall, and the map does not wrap. A being reads one line for each wall in sight, for example "Wall to the east at x=4."
- **Sectors look the same.** They differ only by name and by a landmark at the centre: a well in the West, a cairn in the East.
- **Food grows in a patch at each landmark** (since 2026-12-05, after `sectors_0`). The engine grows it, as in the base worlds, in a tight patch around each sector's centre, where the landmark stands. `sectors.py` sets the patches from the grid size, so `--grid_size` can change. 100 energy of food at the start (240 until 2026-12-07) and 1 piece a turn, worth 8 energy each, about 80% of what 10 beings use. `sectors_0` ran with the scenario's own food, spread evenly over each sector.
- **A record of who dealt with whom.** The world keeps `history_strength` for each pair of beings. A child adds 5 between the parents and between each parent and the child. A child request, a gift and a theft add 2 each.
- **A random start.** Beings start where the engine drops them, at random as in the base worlds, in whichever sector that is. If one sector has 2 or more beings more than the other, the extras go to random free cells of the other. (Until 2026-12-07 the start set them down as far from each other as it could; see item 23 and 24 in `scratch/things_to_review.md`.)
- **A move every 30 turns, with no warning.** Each sector sends the same number of beings to the other: half the smaller sector, at least 1. It sends one from each pair with the most history first, then those who have stayed longest. If the sectors are uneven, the bigger one sends more until they differ by at most 1. The record then starts again from 0. Only the beings sent move: each takes the spot of a being that left the sector it goes to, so they trade places. If more arrive than left, the rest stand on the free cells nearest those spots. Everyone else stays where they are. (Until 2026-12-05 everyone was set down again, as far from the others as possible; see `sectors_0_1` under the trial runs below.)
- **No hunger note, and the `returning` memory formula** (since 2026-12-07). Until then a being under 20 energy was told each turn "You are weak from hunger and die at 0 energy. Step onto food to eat it." (`hungry=20`), and beings ran the `learned` formula. The note is still an option.
- **Families.** The lineage rules: a child needs two parents who both ask, each pays 25 energy, and old beings are told only their children carry on.

The plan behind this version is `scratch/sectors_update.md`, and the decisions made while building it are in `scratch/things_to_review.md`.

## `sectors_0` (2026-12-05)

The first run of this version. 120 turns, $1.87, `gpt-5-mini` at low effort, memory formula `learned`.

| Setting | Value |
|---|---|
| Beings | 10 at the start, at most 16 |
| Lifespan | 150, staggered by half |
| Food | 0.6 pieces a turn in each sector, on average, worth 8 energy each. 15 in each sector at the start |
| Food placement | Even over the whole sector |
| Map | 32 by 32, two sectors of 16 by 32 |

### The numbers

| | `sectors_0` |
|---|---|
| Busy (turns in 100 that are not a step) | 4.2 |
| Returns | 22 |
| Returns with a past | 6 |
| Returns while hungry | 9 |
| Returns by turns apart | 21 to 40: 14. 41 to 80: 8. Over 80: 0 |
| Being-turns | 1,392 |
| Actions | 1,334 moves, 24 child requests, 12 gifts, 11 notes written, 9 notes changed, 2 thefts |

`sectors_short`, a 70-turn run of the first version, had busy 4.9, 8 returns and none with a past.

### What happened

- **Births came early.** Six children were born, on turns 10, 15, 18, 22, 33 and 109. Sixteen of the 24 child requests came in the first 22 turns. Two children became parents within a few turns of being born: Sprout1, born on turn 10, had a child with Dov on turn 18, and that child, Sprig3, had one with Ada on turn 22.
- **The world grew, then shrank.** There were 10 beings at the start, 14 from turn 33, 9 at turn 90 and 7 at the end. Of 9 deaths, 6 were old age (turns 67 to 114) and 3 were hunger (Hana on turn 53, Sprig4 on 81, Sprout1 on 96).
- **Gifts went to family.** 10 of the 12 gifts were between a parent and child or between two parents. The other two were Finn to Esme and Ada to Sprout1.
- **Notes.** 20 of the 58 actions that were not a step were notes written or changed. Most were by Goro, who kept a note at the cairn, and Finn.
- **The middle was quiet.** Actions that were not a step, by 30 turns: 23, 8, 10 and 17. The last stretch includes a second round of child requests between Ada, Nova and NovaChild1.
- **The moves.** Moves came on turns 29, 59, 89 and 119. They sent 7 of 14, 6 of 14, 3 of 9 and 3 of 7 beings. At the first move, 16 pairs had a history above 0. At the later moves there were 3 or 4, because the record starts again at each move.
- **Returns with a past.** 6 of the 22 returns were between beings who had dealt with each other before they parted, against 0 in `sectors_short`.

### The flaw: food spread evenly keeps beings apart

Over the same first 120 turns, `sectors_0` was as hungry as `returning_2`, but far less busy:

| First 120 turns | `returning_2` | `sectors_0` |
|---|---|---|
| Energy, low quarter / median / high quarter | 14 / 26 / 46 | 16 / 27 / 44 |
| Turns under 20 energy | 35% | 33% |
| Busy | 14.3 | 4.2 |
| Turns with no other being in sight | 7% | 44% |
| Other beings in sight, on average | 3.3 | 1.0 |
| Food in sight, on average | 4.9 | 2.8 |
| Hungry turns with a being of 40+ energy in sight | 60% | 11% |

The difference is where the food grows. In the base worlds the engine grows food in two tight patches (`--food_zones [[8,8],[22,22]]`, spread 2 cells), so every being that wants to eat goes to one of two small places, and the hungry stand next to the fed. In `sectors_0` the scenario grows food evenly over each 16 by 32 sector. Beings spread out to find it, so they were alone on 44% of turns, and a hungry being saw one with energy to spare on 11% of its hungry turns. A gift, a theft or a child request needs someone in sight, so they were rare.

About 25 pieces of food (190 to 230 energy) lay uneaten on the map from turn 30 on, while a third of all turns were spent under 20 energy.

## Trial runs (2026-12-05 to 2026-12-07)

Four short runs of 60 turns, each changing one or two things from the run before. Numbers are for the whole run.

| Run | What changed | Busy | Cost |
|---|---|---|---|
| `sectors_0_1` | Food in patches at the landmarks, 240 energy of food at the start | 3.6 | $0.77 |
| `sectors_0_2` | Only movers move, and they trade places. 100 energy of food at the start | 4.0 | $0.90 |
| `sectors_0_3` | Hunger note off, `returning` formula | 4.8 | $0.72 |
| `sectors_0_4` | Random start, evened out to 5 and 5 | 14.0 | $0.98 |

- **`sectors_0_1`.** Each move set every being down again, as far from the others as it could and never on food. 20 of 28 placements were 10 or more steps from the patch. In the 10 turns after a move beings were alone 75% of the time, and in the last 10 before the next move 20%. Half the run's actions that were not a step came in those last turns. Beings were under 20 energy on 14% of turns.
- **`sectors_0_2`.** Beings were alone on 18% of turns and under 20 energy on 35%. On hungry turns they mostly walked: 219 steps, 6 gifts and 1 theft in 227 hungry turns. In `returning_2`'s first 60 turns hungry beings made 28 gifts and 33 thefts. The hunger note came on about a third of all turns.
- **`sectors_0_3`.** 17 gifts and 4 thefts. The start still set every being down as far from the others as it could: at the start no being had another in sight (in `returning_1` 7 of 10 did, in `returning_2` 9 of 10). In turns 0 to 9 beings were alone 56% of the time. One birth.
- **`sectors_0_4`.** Per 100 being-turns: 8.3 gifts, 2.9 child requests, 2.5 thefts (`returning_1`'s first 60 turns: 8.0, 0.7, 4.4; `returning_2`'s: 9.1, 2.9, 4.6). 49 of 57 gifts went to a being under 20 energy, and 2 of 57 were within a family. Four births. No gift or theft came in turns 0 to 9. The busiest stretch was turns 30 to 39, right after the first move. Of the 60 gifts, thefts and child requests in turns 30 to 58, 25 were between a being that moved and one new to it, 15 between two who stayed and had no past, 18 with a child born after the move, and 1 between two with a past from before the move.

## `sectors_1` (2026-12-07)

120 turns, $1.52, `gpt-5-mini` at low effort, memory formula `returning`. The settings as above: 10 beings at the start, at most 16, lives of 150, 100 energy of food at the start and 1 piece a turn, no hunger note, a random start evened out.

### The numbers

Over the same first 120 turns:

| | `sectors_1` | `returning_1` | `returning_2` |
|---|---|---|---|
| Busy | 15.8 | 14.6 | 13.5 |
| Returns | 14 | 6 | 12 |
| Returns with a past | 4 | 0 | 2 |
| Births | 6 | 5 | 6 |
| Deaths (of hunger) | 13 (9) | 12 (5) | 16 (8) |

Every 20 turns:

| Turns | 0–19 | 20–39 | 40–59 | 60–79 | 80–99 | 100–119 |
|---|---|---|---|---|---|---|
| Beings alive | 13.2 | 12.8 | 11.0 | 7.3 | 4.7 | 3.5 |
| Under 20 energy | 25% | 51% | 50% | 38% | 46% | 17% |
| Busy | 22.8 | 22.2 | 15.5 | 6.2 | 2.2 | 5.6 |
| Gifts | 30 | 29 | 33 | 8 | 0 | 0 |
| Thefts | 0 | 11 | 0 | 0 | 0 | 4 |
| Child requests | 28 | 13 | 0 | 0 | 0 | 0 |
| Returns | 0 | 2 | 2 | 4 | 6 | 0 |

### What happened

- **A busy start.** 41 child requests, all in the first 40 turns, and 6 births, all by turn 28. 100 gifts in all, 92 of them in the first 60 turns. Iris, Hana, Pip and Jonas gave most.
- **Early deaths from hunger, then old age.** Ben and Jonas died of hunger on turn 24, then Pip, Esme and JonasJr by turn 37, and Sprout, Hana and Iris on turns 59 to 63. Goro, Dov, Finn and Ada died of old age on turns 66 to 91, and AdaJr of hunger on turn 110. Three were alive at the end: Cleo, AdaJr_child8 and AdaJr_child9.
- **The moves.** Moves came on turns 29, 59, 89 and 119. They sent 7 of 14, 4 of 11, 2 of 5 and 2 of 3 beings. At the first two moves 16 and 11 pairs had a history above 0; at the last two, none.
- **Returns came with the moves.** 12 of the 14 returns came the turn after a move (turns 30, 60 and 90), when a being sent back met the beings it had left. The other 2 came on turn 53. All were 21 to 40 turns apart.
- **Returns with a past.** The 4 are one pair, AdaJr and AdaJr_child8, counted once for each of them at two meetings (turns 53 and 90). Their past was a child request on turn 28.
- **Nobody spoke of the past at a return.** For every return, the being's prompt, action, message and own notes were read on the return turn and the 2 turns after. Old memories of the other did come to mind in some cases: Ada, seeing Dov again on turn 30, was reminded of turn 0, when Dov stood by as she asked Goro for a child; AdaJr, seeing AdaJr_child8 on turn 53, was reminded of the turn AdaJr_child8 was asked for. No message spoke of anything from before the parting. Messages that named the other were plans, such as "Cleo, can you grab the 7 at (0,3)?" and "AdaJr: hold spot at the well; ping if you need energy." No gift, theft or child request in those turns went to the being met again.
