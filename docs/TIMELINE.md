# What we tried and what happened

One row per step, in order. Dates are from the repo history. The long version, with every world and every change, is [WORLD_LOG.md](WORLD_LOG.md). The numbers and how they were measured are in [INTEGRATION.md](INTEGRATION.md).

## At a glance

| # | When | What we tried | How it went |
| --- | --- | --- | --- |
| 1 | Sep 17 to 20 | Read the papers, wrote the proposal | Found the gap |
| 2 | Sep 23 to 28 | Built the memory with links | Worked in built examples |
| 3 | Oct 6 to Nov 3 | Ran it inside a real world | Worked after two fixes |
| 4 | Nov 3 to 10 | First grading by people | The cards were the wrong cards |
| 5 | Nov 10 to 17 | Newer engine, free replay, ACT-R | Worked |
| 6 | Nov 18 to 23 | Pair cards, and a look at why links miss | Found a flaw in the formula |
| 7 | Nov 24 to 27 | The `returning` formula | Worked on replay, too few reunions live |
| 8 | Nov 28 to Dec 1 | Staged reunions with two villages | Got reunions, lost the reason to care |
| 9 | Nov 30 to Dec 1 | A shorter, stricter grading list | 115 cards down to 30 |
| 10 | Dec 1 to 3 | Three people graded | Links did not win |
| 11 | Dec 3 | Asked why | The beings who come back are strangers |
| 12 | Dec 5 | Short trials that stop early, three lines of ideas at once | One setting gave 14 returns with a past in 68 turns. Staged in pairs, the memory used them at 5 of 6 |
| 13 | Dec 6 and 7 | A full pairs world with `returning` live, cards from its returns | Two worlds, 50 returns with a past. A memory of the partner shown at 35 with our formula, 13 with no links |
| 14 | Next | Grade the new cards, a second pairs world | Not done yet |

## Step by step

### 1. Sep 17 to 20. The idea and the proposal

- **Tried:** find what agent memory is missing.
- **Result:** the paper we build on (Hou et al.) forgets by time, similarity and how often a memory was recalled. The ACT-R paper names memory links as future work. One earlier paper added a graph with forgetting and lost to plain search. Nobody lets a link keep a memory alive in a world of many agents.
- **Next:** the proposal went in on Sep 20.

### 2. Sep 23 to 28. Built the memory

- **Tried:** both forgetting curves (Hou and ACT-R), then links between memories through the people, places and things in them.
- **Result:** our numbers match the paper's formula, and with links off the memory gives the same answers as the paper. In built examples a link brought back a memory that had faded under the cutoff. The first settings failed: a link never beat plain similarity until we removed a penalty that was applied twice.
- **Next:** try it in a real world.

### 3. Oct 6 to Nov 3. Ran it inside a real world

- **Tried:** Ben's stand-in server and then his proxy, so the sim can use any model without changes to the sim. One command to run a world.
- **Result:** the first real worlds. They showed two misfits: a being needed to see its own last turn, and a link needed a second hop to reach anything useful.
- **Next:** have people judge what the memory brings back.

### 4. Nov 3 to 10. First grading by people

- **Tried:** a page where three people grade whether a memory that came to mind belongs. Ryan wrote the evaluation protocol.
- **Result:** nobody could read raw logs, so each card became a short script. Many memories counted as brought back by a link were ones the being had seen a turn before. Up to 4 in 10 came from a world's first 30 turns, where nothing happens.
- **Next:** count only memories the being did not already have, and skip the first 30 turns.

### 5. Nov 10 to 17. Newer engine, free replay, ACT-R

- **Tried:** Ben's newer engine with scarce food, births, gifts and thefts. A replay that runs any formula on a recorded world with no model and no cost. ACT-R as a formula. Ryan's scoring tools and Ben's memory databases.
- **Result:** replay gives the recorded picks on every turn, so comparing formulas is free. The newer worlds are the first where a being has something at stake.
- **Next:** ask people a sharper question.

### 6. Nov 18 to 23. Pair cards, and why links miss

- **Tried:** blind pair cards. Each shows a moment and two memories: the one a link brought and the one it pushed out. One card per scene, asked once.
- **Result:** the two memories on a card often read alike (they share 42 in 100 words). The stock formula has a flaw: the newest memory of a person has the strongest link in 99 of 100 turns, so links bring back what the being just saw. Someone back after 20 turns is 0.2 in 100 of the turns with a person in view. At 114 such moments the old memory took a slot 29 times, the same as with no links.
- **Next:** a formula that knows someone was gone.

### 7. Nov 24 to 27. The `returning` formula

- **Tried:** a link pulls harder the longer the person was out of view. We picked its settings on one world and scored it once on 8 worlds it had never seen.
- **Result on replay:** at 97 reunions the old memory came back 52 times. No links 14, chained 13, ACT-R 31. This was our second pick of settings. The first scored 19.
- **Result live:** two worlds had 14 reunions and the old memory came to mind at 6. The formula changed what came to mind on 6 of 1,672 turns. Worlds shrink to 2 or 3 beings by turn 150.
- **Also:** Ben's memory store now runs apart from the sim and gave the recorded picks on all 5,217 turns checked.
- **Next:** a world with more reunions.

### 8. Nov 28 to Dec 1. Staged reunions with two villages

- **Tried:** two villages that spend 15 turns together and 40 apart.
- **Result:** telling the beings to walk failed twice. They "monitored" the food and starved, then stayed to "coordinate". So the world moves them. The first village world had 88 reunions and almost nothing else (1 gift, busy 0.1). Two tries with half the food were flat. A fourth with scarce food had 72 reunions and busy 3.6. At the 88 reunions only ACT-R brought the old memory back (63, against 8 for `returning` and 4 with no links), and it brings back two-turn-old memories too.
- **Next:** stop building worlds and grade what we have.

### 9. Nov 30 to Dec 1. A shorter, stricter grading list

- **Tried:** hand out cards only from busy worlds (5 or more turns in 100 that are not a step), and only when the linked memory is not already in the story on the card.
- **Result:** 115 cards became 62, then 30. In 32 of 58 scenes the link only brought back one of the last four turns, which tests a longer recent window and says nothing about links.
- **Next:** grade the 30.

### 10. Dec 1 to 3. Three people graded

- **Result:** of 25 scenes the replaced memory won 7, the linked memory won 2, 2 were the same and 14 had no majority. Andre 9 to 9. Ryan 5 for the linked memory and 14 for the replaced one. `returning` lost with both. Two graders gave the same answer on 9 of 23 scenes. Ben has 18 cards left.
- **So:** no support for the claim yet, and people do not agree on which memory helps.

### 11. Dec 3. Asked why

- **Tried:** count reunions between two beings with a past (one gave to, took from or asked the other for a child before they parted). Measure how long a memory lasts.
- **Result:** no busy world has more than 4 of them, and 27 of our 30 worlds have none. Beings who deal with each other stay together, and the ones who come back are strangers. A memory loses its place among the three that come to mind after about 10 turns and fades under the cutoff after 40 to 60.
- **Also built:** one-command setup for teammates, a key check before a run, a page that reads a world in plain words and a model's short account of each run.

### 12. Dec 5. Short trials that stop early

- **Tried:** 20 worlds of 70 turns at most, each stopped at the first check it failed, three lines of ideas running at once. Mixed parents (a child only across villages), the harvest (one village fed, one hungry, nothing grows where they meet) and one food area with short sight.
- **Result:** the harvest worked once fed beings were told who was weak. `try_harvest_5`: 14 returns with a past at the second gathering, all 8 beings alive, busy 15.1. Seven pairs, all across villages, each with a gift on record. The best busy world before had 4 in 300 turns. Mixed parents works when a pair asks, which is rare. One food area has nothing that parts beings.
- **What the memory did there, by replay:** at those 14 returns `returning` brought back the memory of the gift 0 times. Recent memories took the slots. We first read that as a job for the memory. It was the world: everyone came back at once.
- **Gatherings in pairs:** `try_pairs_1` sets each being down alone with one partner from the other village. 6 returns with a past, and at 5 of them `returning` brought back a memory of that partner (1 of 6 with no links). The card builder finds those returns. See Era 7 in [WORLD_LOG.md](WORLD_LOG.md).
- **Cost:** $7.95 for all 20. Four were stopped by a check by turn 11 for about ten cents each.
- **Also built:** the trial runner, four new village settings and a skill so any teammate's agent can run trials. See [REUNION_TRIALS.md](REUNION_TRIALS.md).

### 13. Dec 6 and 7. A full pairs world, cards from its returns, grades in git

- **Tried:** `pairs_returning_1`, 180 turns with `returning` live, $1.60.
- **Result:** 18 returns with a past. By replay a memory of the partner was shown on the return turn at 13 of 18 with `returning`, 7 of 18 with no links.
- **What went wrong:** five of eight beings starved, so the last gathering had no pair with a past.
- **A second world, `pairs_returning_3`** ($1.86): food worth 12 and a weak being announced when it comes back into sight. All 8 beings lived. 32 returns with a past. A memory of the partner shown at 22 with `returning`, 6 with no links. Nothing was tuned on it.
- **Both worlds:** 35 of 50 returns with `returning`, 13 of 50 with no links.
- **Cards:** `pairs_v1`, 62 cards from the two worlds, 43 of them on a return with a past. The grading page opens it at `/rescued?set=pairs_v1`.
- **Also, Ben's sectors world:** two walled sectors and a move every 30 turns that splits beings with a past. `sectors_1` is busy at 15.8 with 14 returns, 4 of them with a past, in 120 turns. See [SECTORS.md](SECTORS.md).
- **Grades:** all three graders finished `anchor_v4`. Grades are now shared in `shared_grading/` (`make share-grades NAME=you`), and `make results` loads everyone's.

### 14. Next

- **Grade `pairs_v1`.** It is the first set where the cards are about reunions.
- **The memory:** `returning` brings back the last turn together more often than the deal. Try on replay which memory of a returning being should be kept. Free.
- **Things:** count returns to notes and other things, not only to beings.

## By the numbers

28 merged pull requests, about 100 commits, 30 recorded worlds, 330 cards, about 80 tests, three graders.
