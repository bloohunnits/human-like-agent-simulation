# World log: everything we changed in the simulation and what it did

This is the long version. The one-page version is [TIMELINE.md](TIMELINE.md). The memory formulas and the grading rules are explained in [INTEGRATION.md](INTEGRATION.md).

All 30 worlds can be downloaded, as slim copies (see "What a world saves" in [INTEGRATION.md](INTEGRATION.md)). `make worlds RUNS="returning_2 villages_2"` puts them where `make report` and the world page look.

Every number in the world tables was measured again on 2026-12-04 with the same code (`make report`) on all 30 worlds still on disk. Numbers quoted from a run that was later deleted come from the notes written the day it ran.

## How to read the numbers

- **Busy:** how many turns in 100 are a gift, a theft, a note or a child request and not a step. 5 or more is busy enough to grade.
- **Returns:** how many times a being sees someone again after more than 20 turns apart.
- **With a past:** how many of those returns are between two beings where one gave to, took from or asked the other for a child before they parted.
- **Over 40:** how many returns came after more than 40 turns apart.
- **Engine:** the older engine is the first TerraLingua copy. The newer engine is Ben's copy of a later release, which tells a being who gave to it or stole from it.

## Part 1. Every world, in the order we ran them

### Before the first long world (Sep 23 to Oct 25)

No world from this time is on disk. What ran:

- **Three short worlds** of 3 beings for 12 to 14 turns on `o4-mini`, about 19 cents each. They were for checking that the memory was wired in.
- **What they showed:** Ada said "I'm doing great, thanks!" while stealing 10 energy from Ben, and Ben invited her to lunch the next turn because nothing reminded him. Ada planned a robbery over 5 turns and drained Ben to death. Cleo met nobody and wrote twelve copies of "Moved up."
- **A local model** (Qwen on a laptop) was tried on Oct 26 for 8 beings. It was too slow to finish and its code was removed.

### Era 1. First long worlds, small model (Oct 26)

Older engine, `gpt-5-nano` on low effort, 8 beings who live 300 turns, a 50 by 50 map, a being sees 3 steps, two food areas, a 60-word plan in place of free notes. About $0.38 each.

| World | What was new | Turns | Busy | Gifts | Thefts | Notes | Child requests | Returns | With a past | Over 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `world_chained_1` | Links on | 300 | 0.7 | 0 | 0 | 14 | 0 | 14 | 0 | 0 |
| `world_hou_1` | Links off | 300 | 0.1 | 2 | 0 | 0 | 0 | 28 | 0 | 10 |
| `world_chained_2` | Links on, 12 beings. Stopped at turn 218 | 218 | 2.6 | 0 | 0 | 49 | 1 | 22 | 0 | 22 |

- **What happened:** the action was a step on 99 in 100 turns. Someone else was in view on 18 in 100. Nobody spoke. 14 of 15 deaths were from hunger, often next to food. Beings walked one way until they starved (51 in 100 moves went "right").
- **Did they see food?** Food was in view on 31 to 41 in 100 moves, and the being headed toward it half the time, a coin flip.
- **What the links did:** 87 memories were shown that plain forgetting would not have shown. Only 21 of them had truly faded under the cutoff (median 49 turns old). The other 66 were 3 turns old and had only lost their slot. The 87 were 43 different memories.
- **Lesson:** the links were standing in for a missing short-term memory. The world was too empty and the beings too passive to test anything.

### Era 2. Fix the beings, crowd the world (Oct 28 to 30)

Same engine and model. Each row changes something from the row above it.

| World | What was new | Turns | Busy | Gifts | Thefts | Notes | Child requests | Returns | With a past | Over 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `world_hou_recent3` | Oct 28. Last 3 turns shown, links off | 300 | 0.5 | 6 | 1 | 2 | 0 | 2 | 0 | 2 |
| `world_chained_recent3` | The same, links on | 300 | 0.3 | 5 | 0 | 1 | 0 | 0 | 0 | 0 |
| `world_hou_v6h10g25` | Oct 28. Sees 6 steps, last 10 turns shown, map 25, links off | 300 | 0.0 | 0 | 0 | 0 | 0 | 40 | 0 | 0 |
| `world_chained_v6h10g25` | The same, links on | 300 | 0.0 | 0 | 0 | 0 | 0 | 50 | 0 | 0 |
| `world_hou_fixes` | Oct 28. "All fixes": last 3 turns, sees 6 steps, map 25, one food area, six personas, blocked-move message. Links off | 300 | 1.9 | 38 | 0 | 0 | 0 | 102 | 26 | 4 |
| `world_chained_fixes` | The same, links on | 300 | 4.3 | 64 | 0 | 17 | 0 | 50 | 0 | 6 |
| `world_chained_think` | Oct 29. Adds a line of reasoning and the "short word" hint | 300 | 3.5 | 66 | 0 | 0 | 0 | 76 | 0 | 8 |
| `sweep_nano_medium` | Oct 29. Hint says "a sentence". Nano on medium effort | 300 | 2.6 | 43 | 1 | 5 | 1 | 36 | 0 | 10 |
| `sweep_mini_low` | Oct 30. The same on `gpt-5-mini`, low effort | 300 | 5.9 | 48 | 6 | 60 | 0 | 24 | 0 | 6 |
| `world_chained_tuned` | Oct 30. Nano low, map 30, food in the middle, elder persona softened | 300 | 5.8 | 106 | 1 | 2 | 0 | 51 | 4 | 2 |

What each change did, from the notes of the day:

| Change | Before | After |
| --- | --- | --- |
| Show each being its last 3 turns | Spoke 0.2 in 100 turns, 0 gifts, 37 slot swaps | Spoke 1.7, 5 gifts and thefts, 12 slot swaps. Still starving |
| Show 10 turns, see 6 steps, map 25 | | Nothing but steps. No gift, no note, no theft in either world |
| See 6 steps, map 25, one food area, six personas, a message when a move is blocked, a rule that two beings cannot share a square | Someone in view 29 in 100 turns, 9 blocked moves in 100, 13 hunger deaths | In view 86 (the paper has 80), blocked moves 0.2, hunger deaths 7 and 4. Gifts and thefts went from 5 a run to 55 |
| A line of reasoning before each action, and a hint to say "a short word" | Spoke 1.7 in 100 | Spoke 65 in 100, but 1,212 of 1,219 messages were one word: "hi", "trade", "moving" |
| The hint changed to "a sentence", and three models tried | | Nano medium: real sentences, 4 hunger deaths, 10.5 hours, $2.03. Mini low: real sentences, 25 notes, stood still 31 in 100 moves guarding a well, 9 starved, about $3.35 |
| Map 30, food in the middle, the elder persona no longer calls everyone to the well | The elder sat still 84 in 100 turns | 106 gifts, the most of any world. Beings still walked "up" 71 in 100 moves |

Three checks we ran on these worlds without running a new one:

- **Why beings ignore food.** On 16 real turns with food nearby, the model picked the best direction 50 to 62 in 100 times when it saw only the scene. With its plan and its last 3 turns added it picked the best direction 27 in 100 times. The plan said "move up to survey the upper area" and the history showed it moving up, so it moved up. Our own additions caused the march.
- **What the memory held.** 94 in 100 of the 1,881 memories in the tuned world were raw lines like `Chose action move: {"direction": "up"}`. All 97 true link memories in that world were lines like that.
- **Blocked moves.** A move into a taken square failed without a word 167 times in one world. Ada walked into Ben's square about 35 times in a row and starved two squares from food.

How these worlds compare with the paper's own logs (first 300 turns, 1,766 being-turns):

| | Paper | Ours, best Nano world |
| --- | --- | --- |
| Spoke, in 100 turns | 87 | 65 (one word each) |
| Messages that are all different | 97 in 100 | 37 to 43 in 100 |
| Action is a step | 65 in 100 | 96 in 100 |
| Notes made or edited | about 465 | 0 to 3 |
| Gifts, in 100 turns | 5.2 | 3.5 |
| Walks toward food it can see | 61 in 100 | 47 in 100 |

- **Lesson:** the paper's model wrote a paragraph of reasoning, a note and a message every turn without being asked. A small model given a soft ask does the least it can. Every hint we added to push it showed up as its own artifact.
- **What was graded:** Andre started grading cards from the reasoning world and stopped. The speech was fake: 25 different messages in the whole world, "moving" 520 times, "hi" 419 times. 113 of 120 cards were a memory of a plain step.

### Era 3. Back to the paper's settings, bigger model (Nov 2)

Andre's call: stop inventing prompts and run the world the way the paper did, with only the memory being ours. Older engine, the paper's own wording and 150-word free notes, no personas, no reasoning line, no hints, last 1 turn shown, food at the start cut to 40, map 30, 8 beings.

| World | What was new | Turns | Busy | Gifts | Thefts | Notes | Child requests | Returns | With a past | Over 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `paper_nano` | 100-turn pilot on Nano | 100 | 0.7 | 5 | 0 | 0 | 0 | 24 | 0 | 4 |
| `paper_mini` | 100-turn pilot on Mini | 100 | 0.8 | 0 | 0 | 6 | 0 | 22 | 0 | 4 |
| `paper_mini_b` | Pilot, Mini | 100 | 3.8 | 0 | 7 | 21 | 0 | 16 | 0 | 6 |
| `paper_mini_c` | Pilot, Mini | 100 | 1.3 | 0 | 6 | 4 | 0 | 6 | 0 | 0 |
| `paper_mini_300` | The full world, Mini | 300 | 6.4 | 2 | 3 | 116 | 1 | 94 | 0 | 18 |
| `paper_mini_300_2` | Stopped near turn 62 to save money | 62 | 1.9 | 1 | 7 | 1 | 0 | 12 | 0 | 0 |
| `paper_mini_300_3` | Credit ran out | 167 | 4.0 | 0 | 0 | 43 | 0 | 20 | 0 | 6 |
| `paper_mini_300_4` | Credit ran out | 181 | 0.9 | 0 | 0 | 11 | 0 | 30 | 0 | 8 |
| `paper_mini_300_5` | Stopped near turn 62 | 64 | 0.4 | 0 | 0 | 2 | 0 | 12 | 0 | 4 |
| `paper_mini_300_6` | Stopped near turn 62 | 63 | 1.2 | 0 | 6 | 0 | 0 | 8 | 0 | 0 |

| | Paper | Nano, our hints | Mini, paper wording |
| --- | --- | --- | --- |
| Spoke, in 100 turns | 87 | 77 | 94 |
| Messages all different | 98 in 100 | 37 in 100 | 86 in 100 |
| Notes left, in 100 turns | 9 | 0.1 | 4.6 |
| Gifts and thefts, in 100 turns | 5.7 | 5.7 | 0.3 |

- **What happened:** with the paper's wording Nano spoke on 3 in 100 turns, so Nano was dropped. Mini talked with content: deals to split food, "Hands off the food, I'm taking it", claims on strips of ground.
- **What it cost:** Mini almost never gives. It varies a lot from world to world (it spoke on 10 to 91 in 100 turns across pilots). One world locked into a group march toward a spot that meant something different to each being.
- **Fewer link memories:** the first Mini world had 28 memories brought by links, about 1 in 100 turns, against 97 to 331 in the Nano worlds. Richer memories mean links change the top three less often.
- **Six worlds for grading:** five more were started to get enough cards. Three were stopped near turn 62 to save money and two ran out of credit near turns 166 and 180. A full Mini world cost $3 to $4.
- **Lesson:** `paper_mini_300` is busy (6.4) because of 116 notes. It has 2 gifts and 3 thefts, so none of its 94 returns has a past.

### Era 4. The newer engine: hunger, families, witnesses (Nov 10 to 23)

Ben's newer engine through his proxy, `gpt-5-mini` on low effort, one command (`make run`). 10 beings who live 100 turns.

| World | What was new | Turns | Busy | Gifts | Thefts | Notes | Child requests | Returns | With a past | Over 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `newengine_1` | Nov 10. Food worth 5, lives of 100 turns, a child costs one parent 50 | 125 | 3.1 | 1 | 13 | 12 | 0 | 10 | 0 | 0 |
| `newengine_2` | Nov 10. Food worth 8, family rules, links may go one step further | 300 | 9.6 | 26 | 28 | 48 | 30 | 6 | 0 | 0 |
| `newengine_3` | Nov 23. Witnesses, each parent pays 25, mixed ages, two food areas, at most 20 beings | 300 | 3.1 | 3 | 21 | 10 | 0 | 4 | 0 | 0 |

What each change did:

| Change | Why | What happened |
| --- | --- | --- |
| Food worth 5 a piece, not 10 | On the older engine about 10 energy of food appeared a turn for 8 beings who burn 8. Food piled up past 1,000 | `newengine_1`: too scarce. 4 beings left by turn 89, 13 thefts and 1 gift |
| Food worth 8, a child needs two parents who both ask, parents and child are told about each other, old beings are told only children carry on | So the world goes on through births, not free new beings | `newengine_2`: 27 child requests, 55 thefts and 20 gifts remembered, apologies like "taking 1 energy to avoid death, I will return it asap". Only 3 requests became a birth. Everyone died of old age near turn 100 and 2 or 3 beings were left |
| Each parent pays 25, not one parent 50 | 3 of 27 requests became births because the partner needed all 50 | Births went to 8 and 9 in the two `returning` worlds |
| First beings start at different ages | The population fell from 8 to 2 at turn 100 | The first deaths spread out. Worlds still shrink to 2 or 3 beings by turn 150 |
| Beings in sight are told about gifts, thefts, births, deaths and who looks weak | A being only knew what happened to itself, so "Ben stole from Ada" could never be a third being's memory | 161 witnessed memories in a test world |
| Two food areas out of sight of each other | So groups part and meet again | `newengine_3`: 4 returns. It did not work. The world was quiet (3 gifts, 21 thefts, no child requests) |
| No more than 20 beings | So a baby boom cannot run up the bill | |

- **Lesson:** this engine is the first where something is at stake. Its busy worlds are busy because beings are under 20 energy on a quarter of their turns and have children.
- **Lesson:** the same settings give very different worlds. `newengine_3` and `returning_1` differ only in the memory formula and luck, and one has 3 gifts and the other 104.

### Era 5. Worlds lived on the `returning` formula (Nov 27)

Same settings as `newengine_3`. The beings use the `returning` formula, where a link pulls harder the longer someone was out of view.

| World | What was new | Turns | Busy | Gifts | Thefts | Notes | Child requests | Returns | With a past | Over 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `returning_1` | Credit ran out at turn 181 | 181 | 18.4 | 104 | 30 | 5 | 49 | 6 | 0 | 0 |
| `returning_2` | All 300 turns | 300 | 10.4 | 72 | 39 | 5 | 27 | 12 | 2 | 2 |

- **What happened:** the two busiest worlds we have. 104 and 72 gifts, 49 and 27 child requests, 8 and 9 births.
- **Returns:** 14 times someone came back after more than 20 turns (as counted that day), and an old memory of them came to mind at 6. All 14 were before turn 65.
- **How much the formula did:** it changed what came to mind on 6 of 1,672 turns past the warm-up.
- **Lesson:** of 201 gifts in the three busy worlds, 95 went to a child and 104 left the receiver still hungry. Beings who deal with each other are family and they stay together.

### Era 6. Staged reunions: the villages (Nov 28 to Dec 1)

A new set of rules on the same engine: two villages, a meeting ground between them, a calendar. Beings outlive the run, the map is 48 by 48, and food is twice what they burn.

| World | What was new | Turns | Busy | Gifts | Thefts | Notes | Child requests | Returns | With a past | Over 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `villages_1` | Nov 28. 8 beings, 15 turns together, 40 apart, plenty of food | 180 | 0.1 | 1 | 0 | 0 | 0 | 88 | 4 | 56 |
| `villages_2` | Dec 1. The calendar on the busy settings | 160 | 3.6 | 3 | 21 | 5 | 12 | 72 | 0 | 0 |

Every try, including the ones we deleted:

| Try | What was different | What happened | Cost |
| --- | --- | --- | --- |
| 1, deleted | Notes told beings where food grows and how far | They stood beside food "monitoring" it. 5 of 8 starved by turn 84 | $1.48 |
| 2, deleted | Added "step onto food to eat it" | They ate, then stayed at the meeting ground to "coordinate" while food grew at home. Stopped at turn 53 | $0.68 |
| Six short trials, deleted | Small fixes to the notes and the rules | | $1.43 |
| `villages_1` | The world sets beings down where they should be. 15 turns together, 40 apart | All 8 alive at turn 180. 88 returns, 1 gift, no theft | $2.12 |
| 4, deleted | Half the food | The calendar worked. Beings set down on food never went hungry. No gift, no theft. Stopped at turn 71 | $0.82 |
| 5, deleted | Half the food and room for 4 children | 1 child, 4 thefts. Credit ran out at turn 57 | $0.69 |
| `villages_2` | The calendar on the busy settings: 10 beings, 100-turn lives, up to 16, 10 turns together and 30 apart | 72 returns, 21 thefts, 12 child requests, 3 gifts. 5 births by turn 31 and none after. 13 alive at turn 40, 5 at 80, 2 at 160 | $1.69 |

What each formula would have brought to mind at the returns, by replay:

| World | No links | Chained | `returning` | ACT-R |
| --- | --- | --- | --- | --- |
| `villages_1`, 88 returns | 4 | 4 | 8 | 63 (and 29 two-turn-old memories with them) |
| `villages_2`, 72 returns | 1 | 1 | 5 | 7 |

- **Lesson:** a calendar makes returns every time. It also takes away hunger, and a world with no hunger has no gifts.
- **Lesson:** the map wraps around. Beings who kept walking west reached the east village, so the second parting of `villages_1` brought back 2 beings. A rule now sets a stray back.
- **Lesson:** when many beings return at once they compete for three slots. `returning` lost narrowly in `villages_1` (its best old memory scored 0.57 against 0.63 for the third slot).

### All 30 worlds on one measure (Dec 4)

Returns with a past was added on Dec 3 and first measured on 7 worlds. Measured on all 30:

- **27 worlds have none.**
- **`returning_2` has 2, `villages_1` has 4, `world_chained_tuned` has 4.**
- **`world_hou_fixes` has 26.** It is a quiet world (busy 1.9) on the older engine with no links. Two pairs, Ada with Ben and Ada with Finn, traded gifts in the first turns and then met again every 22 to 25 turns around one food area for the whole run. It was never on a grading list.

So the statement "no world has more than 4" is true of the busy worlds only. One quiet world shows that a pair who deal early and then circle one food area will keep meeting.

### Era 7. Short trials for returns with a past (Dec 5)

A new way of working: a world is run for 70 turns at most, read while it runs, and stopped at the first check it fails (`scripts/trial.py`). Several run at once. Every trial and its note is in [REUNION_TRIALS.md](REUNION_TRIALS.md). 20 trials cost $7.95, less than four full worlds.

Three lines of ideas, each from a lesson above:

| Line | The idea | What happened |
| --- | --- | --- |
| Mixed parents | A child needs parents from different villages, so the calendar parts the two who asked | It works when a pair asks: 2 returns with a past in `try_exo_3`. With plenty of food asking is rare: of 4 worlds with lives of 100, 2 had one pair and 2 had none. Telling beings their time is short changed nothing |
| The harvest | One village gets the food while apart, and nothing grows at the gathering. The season moves at each parting | Hunger alone started no deals, even at 11 energy next to fed beings. With `weak` 25, so fed beings are told who is weak, they gave: **`try_harvest_5` has 14 returns with a past at the second gathering, all 8 alive, busy 15.1** |
| One food area | No calendar, sight of 3, long lives, as in `world_hou_fixes` | Busy, with families and gifts. Nothing parts the beings, so almost no returns. More food made it quiet |

| World | What was new | Turns | Busy | Gifts | Thefts | Child requests | Returns | With a past | Alive | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `try_harvest_5` | Start apart, all the food at one village, 12 turns together where nothing grows, 24 apart, `weak` 25 | 68 | 15.1 | 36 | 5 | 0 | 32 | 14 | 8 of 8 | $0.82 |
| `try_harvest_6` | The same with mixed parents, lives of 100 and room for 3 children | 64 | 15.1 | 49 | 9 | 8 | 34 | 10 | 9 of 11 | $0.82 |

- **What happened in `try_harvest_5`:** the east village ate nothing for 24 turns and arrived at the gathering weak. Four west beings gave to Hana and Ben on turns 25 to 29. The villages parted. At turn 60 they met again: 7 pairs, every one across villages, each with a gift on record. This time the west came in weak and the east gave back.
- **Lesson:** a gift needs the giver to know who is in need. Under 20 energy the being itself is warned. Others are only told when it drops under `weak`, which was 10.
- **Lesson:** children add deals and cost lives. With mixed parents on top, two of the four lean beings starved after paying for a child.
- **What came to mind at those returns, by replay:** nothing about the gift. At the 14 returns in `try_harvest_5` and the 10 in `try_harvest_6`, no links, chained and `returning` brought back the memory of the deal 0 times. ACT-R did 3 times of 24, all in `try_harvest_6`. Under `returning` the memories shown at turn 60 were from turns 36 to 59, the stretch apart. Ben's memory "Esme gave you 5 energy" from turn 28 was as alike as the winners (0.75 against 0.74) and had faded to 0.30 against their 0.96. Four beings return at once and there are three slots, often two, because these memories are long and the prompt allows 600 tokens of them.
- **Lesson, corrected the same night:** we first read this as a job for the memory. It was the world. A full gathering brings four beings back at once into a scene that reads like the turns before it, and no link can win there.

**Gatherings in pairs (`try_pairs_1`, 68 turns, $0.68).** The same world with `pairs` on: at a gathering each being is alone with one fixed partner from the other village, out of sight of everyone else. Each fed being gave to its partner (13 gifts). At turn 60 there were 6 returns with a past, each to that same partner, and they went on dealing: gifts both ways, two child requests, one birth.

| At the 6 returns, by replay | No links | Chained | Returning | ACT-R |
| --- | --- | --- | --- | --- |
| A memory from the last time with the partner came back | 1 | 1 | 5 | 5 |
| The memory of the gift turn came back | 1 | 1 | 0 | 4 |

- **Why it works:** a memory of a pair gathering is 40 to 90 words and names one being. In the full gatherings it was 150 to 330 words and named up to seven.
- **What is still off:** `returning` shows the last turn together (the parting words), not the gift. And the beings ran on chained, so they did not see these memories.
- **The cards:** the card builder under `returning` finds 9 moments in this world and 5 are the returns. In the two harvest worlds it found 10 and none was a return. Cards about reunions need a world that stages them one at a time.
- **Three free checks on the harvest worlds, same night:** storing each deal as its own short memory brought it back at 3 of 14 and 0 of 10 returns, as filler. Reading all 24 returns, the old gift helped more than the memory shown in none of them, because the scene was about something else. And returns to notes are not counted at all: 35 in `try_harvest_5`, 5 by the note's writer.
- **Lesson:** a return has to be one being coming back, to a scene where that being is what matters.

**The first full pairs world (`pairs_returning_1`, Dec 6, 180 turns, $1.60).** The same settings with `returning` live, so beings saw the memories. Five gatherings. Busy 12.7, 58 gifts, 30 thefts, 2 births. 18 returns with a past: 8 at turn 60, 6 at turn 96, 4 at turn 132.

| At the 18 returns, by replay | No links | Chained | Returning | ACT-R |
| --- | --- | --- | --- | --- |
| A memory from the last time with the partner was shown on the return turn | 7 | 7 | 13 | 15 |
| The same, within three turns | 11 | 11 | 15 | 18 |
| The memory of the deal turn was shown | 4 | 4 | 5 | 6 |

- **What went wrong:** five of the first eight beings starved (turns 72, 96, 103, 146, 147). The lean village gets no food for 48 turns in a row (a gathering, the lean stretch, then the next gathering). The pairs thinned out and the last gathering had no pair with a past.
- **What the hunger made:** starving beings took 1 energy at a time and promised to repay. One wrote a note, "Owe Ben 1 energy".
- **The cards:** a new set, `pairs_v1`. From this world it has 33 cards, 14 of them on a return with a past. The second pairs world below added 29 more, every one on a return, so the set is 62 cards with 43 on a return with a past, out of 50 such returns. It is built with `--returns-first`, which takes returns with a past first and joins a scene from one being's moments only. Grade it at http://127.0.0.1:5057/rescued?set=pairs_v1 after `make grade`.
- **Lesson:** the settings need hunger that weakens and does not kill, so the same pairs meet four times.

**The second full pairs world (`pairs_returning_3`, Dec 7, 180 turns, $1.86).** Two changes: food worth 12 and not 8, and `weak_on_sight`, so a weak being is announced to its partner when it comes back into sight. All 8 beings lived to the end. Busy 8.3, 94 gifts, 2 thefts. 32 returns with a past, 8 at each of turns 60, 96, 132 and 168. Nothing was tuned on this world.

| At the 32 returns, by replay | No links | Chained | Returning | ACT-R |
| --- | --- | --- | --- | --- |
| A memory from the last time with the partner was shown on the return turn | 6 | 6 | 22 | 24 |
| The same, within three turns | 8 | 7 | 24 | 30 |
| The memory of the deal turn was shown | 1 | 1 | 8 | 11 |

- **Both full worlds together:** 50 returns with a past. A memory of the partner was shown at 35 with `returning` and at 13 with no links. ACT-R reaches 39 and changes the prompt about ten times as often (30 to 38 link picks in 100 turns, against 2 to 3).
- **The try before it (`pairs_returning_2`, stopped at turn 37, $0.36):** the weak bar was raised to 35 and nobody gave. A being is announced as weak only on the turn it drops under the bar. At 35 that happened at home, so the partner was never told. That is why `weak_on_sight` exists.
- **Why the parting words come back and not the deal:** for each being in view `returning` spares one memory from the crowd penalty, the one with the strongest link, and the newest link is always a little stronger. Sparing is worth 2.4 to 3.5 times the link score. On the two earlier pairs worlds a rule that spares a memory of a deal first ("deed") took the deal from 5 of 24 to 15 of 24. Run once on this world, which it had not seen, it gave 11 of 32 against 8, with 20 against 22 for any partner memory. A small gain, so it is not in `variants.py`.
- **Lesson:** a need has to be seen at the moment of the return. The gift at one gathering is what makes the next return a return with a past, and the weak partner in view is what gives the old gift something to bear on.
- **Not known yet:** whether the pasts carry to a third gathering, and whether a second world with the same settings does the same. It is one trial. All 24 returns come from two gatherings, so they are not 24 separate cases.

## Part 2. What we changed in the memory

| When | Change | Why | What it did |
| --- | --- | --- | --- |
| Sep 23 | The paper's formula as written | Start from the source | A memory nobody recalled was dead in about 5 turns. The paper never says what one unit of time is |
| Sep 25 | Time counted in units of 25 turns | So a memory lasts about 125 turns | Matches the paper's curve at turn scale |
| Sep 25 | Our memories replaced the engine's notes | To test the memory alone | Beings forgot their own plan every turn and agreed on the same trip again and again |
| Sep 25 | A 60-word plan kept next to the memories | Fix for the line above | Worked, but small models copied the plan into their speech and marched (Era 2) |
| Sep 25 | Links through people, places and things in a memory | The idea | In a built example a faded memory came back through a link |
| Sep 29 | A link may go one step further (`chained`) | Andre saw that the first example was one memory. The thing in view was already in its text, so similarity found it | Links can now reach a memory that never names the thing in view |
| Oct 28 | Each being is shown its last turns | Links were being used as short-term memory | Slot swaps fell from 37 to 12 in a world |
| Nov 10 | Gifts, thefts and births go into memory as plain sentences ("Ben gave you 3 energy") | The store held raw action records | Cards and prompts became readable |
| Nov 2 | Free notes again, 1 recent turn | The paper's settings | Speech with content on Mini |
| Nov 10 | Replay: any formula on a recorded world, no model | Comparing formulas cost a world each | Matches the recording on every turn. Free |
| Nov 10 | A link memory counts only if the being did not have it the turn before and it is older than the turns shown | Most counted memories were repeats | Six graded worlds had 34 real ones in total |
| Nov 10 | The formula named at launch now wins over the settings file | The file reset `chained` to `learned` | The six graded worlds had really run on `learned` |
| Nov 16 | ACT-R as a formula | The proposal's base | On 23 grades it ranked a "belongs" memory above another 74 in 100 times (chained 60, no links 44). It also brings back many two-turn-old memories |
| Nov 18 | Nothing is counted in a world's first 30 turns | A being with a dozen memories has its top three reshuffled by any link | 4 in 10 link memories had come from those turns |
| Nov 24 | `returning`: a link pulls by how long the thing was gone | The newest memory of a person had the strongest link in 99 of 100 turns | On 8 unseen worlds the old memory came back at 52 of 97 returns (no links 14, ACT-R 31). Second pick of settings, the first scored 19 |
| Nov 26 | `returning` saves when each thing was last seen | So a paused world resumes the same | |

What we measured about the stock formula on real worlds (Nov 16 to 23):

- Similarity is not comparable from turn to turn. Its average in one turn ranges from 0.18 to 0.75.
- The three slots are almost always full, so the cutoff almost never decides anything.
- 77 in 100 picks are the same memory as the turn before.
- 17 in 100 picks are the turn the prompt already shows.
- A being that knows someone well has about 27 memories tagged with them. The penalty for a crowded link cuts each one to about a third.
- 97 to 99 in 100 turns with a person in view are someone who was also there the turn before.
- At 114 returns the old memory was above the cutoff every time and took a slot 29 times, the same as with no links.

## Part 3. What we changed in how we measure

| When | Change | Why |
| --- | --- | --- |
| Oct 26 | People grade each memory a link brought: "Yes, and it matters", "Yes, but it doesn't matter", "No" | Andre's design: the math picks the set, people judge it |
| Oct 26 | A model as judge, to be trusted only if it matches people | Two models disagreed with each other on 31 cards (kappa 0.15) |
| Oct 30 | An audit of the cards found 29 problems | The graded memory was already printed in the story on 61 to 85 in 100 cards. There was no control. 631 cards were about 140 different memories |
| Oct 30 | Each moment gets two cards: the link's memory and the one it pushed out | A "belongs" rate needs something to beat |
| Nov 3 | Three named graders, each grades every card | We need to know whether people agree |
| Nov 3 | Ryan's evaluation protocol and log tools | Rules fixed before any grade exists |
| Nov 10 | Cards as a short script, with two small maps | Nobody could read the raw records |
| Nov 10 | A new set of real link memories only | 41 of 57 moments were memories the being already had |
| Nov 19 | One blind pair card for a swap: memory A or B, which helps more | Grading two memories apart cannot say which is better |
| Nov 19 | Newer engine only | Only those worlds have gifts, thefts and births |
| Nov 21 | One card per scene, asked once, and a list that ends | Beings standing together gave near copies. Grading felt like starting over each time |
| Nov 21 | A grade stays with its card for good | Rewording a card had dropped its grades |
| Nov 30 | Busy worlds only | A memory can only help where something is at stake |
| Dec 1 | No card whose linked memory is one of the last four turns | 32 of 58 swaps only tested a longer recent window |
| Dec 3 | Returns with a past, memory by age, a page that reads a world | To see why the grades came out flat |

What the audit of Oct 30 found about behavior, which still holds:

- On the turn a link brings a memory back, the being repeats its last action 78 to 98 in 100 times.
- It names a person from that memory in its reasoning 3 in 100 times, against 1 in 100 for memories it never saw.
- So there was no sign in the logs that a linked memory changed what a being did. A human grade is a judgment of whether the memory fits, and we treat it as that.

## Part 4. What we learned

### About the beings

1. **A small model does the least it can.** Nano on low effort stepped on 99 in 100 turns, never spoke and starved beside food.
2. **It reads a hint to the letter.** "A short word" gave one-word messages. "Keep the plan unchanged when nothing changed" gave 300 turns of walking up.
3. **More context made it worse.** The best move fell from 50 to 62 in 100 with the scene alone to 27 with a plan and three turns of history. Ten turns of history gave worlds with nothing but steps. The paper saw the same with 20.
4. **A bigger model talks for real and does not survive better.** Mini invented a ritual at a well, guarded it and 9 starved.
5. **Personas make behavior and bend it.** The trader made gifts. The elder made everyone stand at the well.
6. **Told to go somewhere, beings "monitor" and "coordinate".** The world has to move them.
7. **Mini changes a lot from world to world.** One setting, very different worlds.
8. **Beings repeat themselves.** In `newengine_2`, 303 of 1,314 spoken turns open with one of four "holding" phrases.

### About the worlds

9. **An empty map tests nothing.** At map 50 and sight 3 someone was in view 18 in 100 turns. At map 25 and sight 6 it was 86.
10. **Failures have to be said out loud.** Blocked moves failed in silence 167 times.
11. **Plenty of food ends social life.** Scarce food brought hunger, and hunger brought gifts and thefts.
12. **Children have to be affordable.** 3 of 27 requests became births until each parent paid half.
13. **Same age means same death.** Whole worlds emptied at turn 100. Mixed ages help at the start and worlds still shrink to 2 or 3 by turn 150.
14. **A being only knows what happens to it** unless the world tells onlookers.
15. **Two food areas did not make beings part and return.**
16. **A calendar makes returns and removes hunger.** We have not had both in one world.
17. **A world can be busy for three different reasons:** notes (`paper_mini_300`), gifts from a persona (`world_chained_tuned`), or hunger and children (`returning_1`). Only the last gives beings a past with each other.
18. **Returns between beings with a past are rare.** 27 of 30 worlds have none.
19. **Worlds cannot be repeated.** The engine takes a seed and does not use it.

### About the memory

20. **The paper's time scale does not work per turn.**
21. **Most of what links bring is recent.** They win a slot for a memory a few turns old far more often than they save an old one.
22. **The limit is three slots, not forgetting.** A memory loses its slot after about 10 turns and fades under the cutoff after 40 to 60.
23. **The stock link favors the newest memory of a person.**
24. **Smarter beings gave fewer link memories.** 331 on Nano with reasoning, 79 on Mini.
25. **A memory is a whole turn.** Two memories on a pair card share 42 in 100 words, so graders often cannot tell them apart.
26. **A settings bug can change what you graded.** Six worlds ran on a different formula than their name said.

### About measuring

27. **Models used as judges did not agree with each other.**
28. **People do not agree either.** Two graders gave the same answer on 9 of 23 scenes.
29. **A card must not give the answer away.** The memory was already in the story on most early cards.
30. **Recency is easy to spot,** even with ages hidden.
31. **Replay is exact and free,** and it only shows what would have come to mind, not what a being would have done.
32. **Pick on one world, score on others, and say which pick it was.**
33. **Count chances before results.** Busy and returns with a past tell you whether a world can test the claim before anyone grades it.

### About running things

34. **Credit ran out four times** (Nov 1, Nov 3, Nov 27, Nov 30). A world with no credit still "finishes", with every being failing. Runs now check first.
35. **Look at a world at turn 50** and stop it if beings sit still.
36. **A laptop model was too slow** for 8 beings.
37. **Windows read our files in a different encoding,** which changed card fingerprints until every read named UTF-8.
38. **The logs saved far more than any tool read.** Every link path of every memory was written every turn, so a world grew with the square of a life. Saving only what tools read took `villages_1` from 931 MB to 195 MB with every tool's output unchanged.

## Part 5. What we tried and dropped

| Dropped | Why |
| --- | --- |
| Local model | Too slow |
| Personas, the reasoning line, the message hints | Each one showed up as its own artifact |
| The 60-word plan as the default | Small models copied it into speech |
| `gpt-5-nano` | Barely talks with the paper's wording |
| 10 turns of history | Worlds with nothing but steps |
| Named places ("berry patch") | One had no food near it and drew beings away |
| The first three card sets | Fake speech, repeats, no control |
| Grading single memories for a swap | Cannot say which of two is better |
| Telling village beings where to walk | They did not go |
| Half food in the villages | Beings set down on food do not go hungry |
| Two food areas as the way to get returns | 4 returns |

## Part 6. What each kind of world costs

| World | Cost |
| --- | --- |
| 3 beings, 14 turns, `o4-mini` | $0.19 |
| 8 beings, 300 turns, Nano low | $0.38 to $0.63 |
| 8 beings, 300 turns, Nano medium | $2.03, 10.5 hours |
| 8 beings, 300 turns, Mini low, older engine | $3 to $4 |
| 10 beings, 300 turns, Mini low, newer engine | $1.45 to $2.08 |
| Villages, 160 to 180 turns | $1.69 to $2.12 |
| Building the villages world, all tries | $5.71, then $1.51 for the half-food tries |
| A model's account of a world | about half a cent |

## Part 7. What nobody has run yet

- Grades on the return cards (`pairs_v1`). Both full pairs worlds are in Era 7.
- A rule for which memory of a returning being to keep, tested on a world it was not tuned on. One try is in Era 7.
- Other ways to bring one being back at a time: partners that change, a visitor, a wall between two halves of the map.
- Counting returns to things, and cards for them.
- Long lives on the newer engine (`--agent_lifespan 300`).
- A bigger model on the newer engine.
- The same world twice, links on and off. The engine cannot repeat a world, so this needs several runs of each.
- The stray rule in the villages with the real model.
- Named places at the food areas, so memories link through places and not only people.
- Children who start with a few of their parents' memories.
- A check of what a being does after a return with a past.

## Who built what

- **Andre:** the research notes and proposal, both forgetting curves, the links, the formulas, the worlds and their rules, replay, the grading and world pages, this log.
- **Ben:** the stand-in model server and the proxy that lets the sim use any model, the newer engine, the memory databases, and the design of the memory store that runs apart from the sim.
- **Ryan:** the evaluation protocol, the tools that pull rows out of world logs, the retrieval scores and the offline behavior pilot with its scoring.
- **All three:** the grades.
