# Reunion trials

Short tries at a world where beings deal with each other, part for more than 20 turns and meet again. Each one is stopped as soon as a check fails. This page is written by `make trials` from the records in `trials/`. Do not edit it by hand. How to run one: `.claude/skills/reunion-trial/SKILL.md`.

24 trials, $16.51 in all.

| Trial | Idea | Turns | Alive | Busy | Gifts | Thefts | Child requests | Pairs | Returns | With a past | Cost | How it ended |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `try_smoke_1` | Smoke test of the trial runner: mixed parents, stopped at turn 3 by a check that cannot pass | 3 of 8 | 8 | 8.3 | 0 | 0 | 0 | 0 | 0 | 0 | $0.03 | Stopped early |
| `try_exo_1` | Mixed parents with room for 6 children: a child request is always across villages, so the parents part and meet again | 11 of 70 | 8 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | $0.13 | Stopped early |
| `try_orbit_1` | One food area, sight of 3 steps and lives of 300 turns on the busy settings: beings lose sight of each other and come back to the same food | 31 of 70 | 9 | 6.4 | 9 | 5 | 4 | 5 | 0 | 0 | $0.38 | Failed |
| `try_harvest_1` | Start apart for 28 turns with all the food at one village, then a gathering where nothing grows: the lean village arrives at 22 energy and drops under 20 next to fed beings | 11 of 70 | 8 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | $0.10 | Failed |
| `try_exo_2` | Mixed parents with lives of 100 turns instead of 400: a being that sees about 100 turns left asks for a child at the first gathering, and it can only ask across villages | 0 of 70 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | $0.00 | Failed |
| `try_exo_3` | Mixed parents with lives of 100 turns: beings who feel short of time ask for a child, and only across villages | 55 of 70 | 9 | 1.2 | 0 | 0 | 2 | 1 | 40 | 2 | $0.72 | Stopped early |
| `try_harvest_2` | Start apart with all the food at one village, then a gathering where nothing grows: the lean village arrives hungry next to fed beings | 38 of 70 | 8 | 2.7 | 0 | 0 | 0 | 0 | 6 | 0 | $0.42 | Stopped early |
| `try_orbit_2` | One food area, sight of 3 steps and lives of 300 turns on the busy settings: beings lose sight of each other and come back to the same food | 49 of 70 | 8 | 28.6 | 69 | 19 | 15 | 14 | 2 | 2 | $0.71 | Stopped early |
| `try_harvest_3` | Same harvest world with a 12-turn gathering instead of 8: the lean village spends about 9 turns under 20 energy next to fed beings | 42 of 70 | 8 | 0.3 | 0 | 0 | 0 | 0 | 4 | 0 | $0.46 | Stopped early |
| `try_orbit_3` | try_orbit_2 with room for no extra beings (max 10): fewer births, so less hunger and a cheaper turn, so the world lives long enough for a second round of meeting again | 26 of 70 | 10 | 0.4 | 0 | 0 | 0 | 0 | 0 | 0 | $0.28 | Stopped early |
| `try_exo_4` | Mixed parents with lives of 100 and a shorter calendar (6 together, 22 apart) so the third gathering at turn 56 fits under the cost cap | 10 of 60 | 8 | 2.5 | 0 | 0 | 0 | 0 | 0 | 0 | $0.11 | Stopped early |
| `try_harvest_4` | Same as try_harvest_3 with weak 25: fed beings are shown the lean village as weak from its first turn at the gathering, so a giver knows who needs energy | 63 of 70 | 8 | 3.0 | 12 | 2 | 0 | 7 | 2 | 0 | $0.71 | Stopped early |
| `try_orbit_4` | try_orbit_2 with 6 beings at the start instead of 10: children still come, but a turn costs less so the world can reach a second round of meeting again | 50 of 70 | 4 | 28.4 | 43 | 18 | 6 | 9 | 0 | 0 | $0.39 | Stopped early |
| `try_harvest_5` | try_harvest_4 with apart 24 so the second gathering starts at turn 60 and fits under the cost cap: do the cross-village givers meet again with a past | 68 of 68 | 8 | 15.1 | 36 | 5 | 0 | 18 | 32 | 14 | $0.82 | Ran to the end |
| `try_exo_5` | try_exo_4 with old_age 120: every being hears from turn 0 that it has about 100 turns left and only its children carry on, so asking across villages at the first gathering is common, not luck | 9 of 60 | 8 | 4.2 | 0 | 0 | 0 | 0 | 0 | 0 | $0.10 | Stopped early |
| `try_orbit_5` | try_orbit_2 with twice the food (spawn rate 2) and room for 14: parents who pay for a child live long enough to part and meet again | 26 of 56 | 9 | 10.3 | 6 | 0 | 0 | 1 | 0 | 0 | $0.29 | Stopped early |
| `try_exo_6` | try_exo_5 with meeting_food false: nothing grows at the gathering, so beings spend it with each other instead of eating, and can only ask for a child across villages | 8 of 60 | 9 | 3.0 | 0 | 0 | 2 | 1 | 0 | 0 | $0.09 | Stopped early |
| `try_orbit_6` | try_orbit_2 with food worth 12 instead of 8 and room for 14: half as much food again, not twice, so families still form and parents who paid live to meet again | 52 of 56 | 8 | 7.7 | 28 | 0 | 4 | 9 | 0 | 0 | $0.71 | Stopped early |
| `try_harvest_6` | try_harvest_5 with mixed parents, lives of 100 and room for 3 children: hunger gifts and child requests across villages in one world | 64 of 64 | 9 | 15.1 | 49 | 9 | 8 | 24 | 34 | 10 | $0.82 | Ran to the end |
| `try_pairs_1` | The harvest world with gatherings in fixed pairs: each being meets one partner from the other village, alone, so a return is one being coming back | 68 of 68 | 8 | 6.3 | 23 | 0 | 3 | 6 | 8 | 6 | $0.68 | Ran to the end |
| `pairs_returning_1` | A full world on the pairs settings with the returning formula live: five gatherings, each being alone with one partner from the other village | 180 of 180 | 5 | 12.7 | 58 | 30 | 4 | 19 | 20 | 18 | $1.60 | Ran to the end |
| `pairs_returning_2` | The full pairs world again with hunger that weakens and does not kill: food worth 12 and not 8, and a being is called weak under 35 and not 25 | 37 of 180 | 8 | 0.3 | 0 | 0 | 0 | 0 | 2 | 0 | $0.36 | Stopped early |
| `pairs_returning_3` | The full pairs world with food worth 12, and a weak being is announced when it comes back into sight, so the partner at each gathering is told | 180 of 180 | 8 | 8.3 | 94 | 2 | 0 | 16 | 32 | 32 | $1.86 | Ran to the end |
| `pairs_terra_1` | The pairs_returning_3 world again with only the model changed, gpt-6.1-terra in place of gpt-5-mini, to see what a bigger model does at a reunion | 180 of 180 | 8 | 2.7 | 36 | 0 | 0 | 12 | 34 | 32 | $4.74 | Ran to the end |

## Each trial

### `try_smoke_1`

- **Idea:** Smoke test of the trial runner: mixed parents, stopped at turn 3 by a check that cannot pass
- **Settings:** villages, `--max_agents 12 --scenario_options {"together":8,"apart":24,"mixed_parents":true}`
- **Checks:** `3:with_past:1`. Cost cap $0.15
- **How it ended:** stopped early, at turn 3, with_past was 0 and the check asked for at least 1
- **What we saw:** Runner test only. The world started on its own port, was read while running and was stopped at turn 3 by the check. Nothing to learn about the world from 3 turns.

### `try_exo_1`

- **Idea:** Mixed parents with room for 6 children: a child request is always across villages, so the parents part and meet again
- **Settings:** villages, `--max_agents 14 --scenario_options {"together":8,"apart":24,"mixed_parents":true}`
- **Checks:** `10:asks:2`, `34:alive:6`, `37:with_past:1`. Cost cap $0.70
- **How it ended:** stopped early, at turn 11, asks was 0 and the check asked for at least 2
- **What we saw:** Stopped at turn 11 by the check 10:asks:2 (asks was 0). Cost $0.12. All 8 beings only stepped for 11 turns: 0 gifts, 0 thefts, 0 child requests, busy 0.0. The child request was on every being's menu on turns 2 to 8 with only other-village names in it, so mixed_parents works and nobody used it. Each being read 'Remaining lifespan: 411' and walked to food. In villages_2 (lives of 100) Goro asked at turn 0 with 68 turns left and Hana at turn 1 with 110 left. So I think long lives are why nobody asks. Next: the same world with --agent_lifespan 100. Runner fault: it crashed while stopping the world (PermissionError in stop_group, os.killpg(pgid, 0)), so this record still says 'running' with no end time and the round counts it at its $0.70 cap. The world itself did stop, I checked the process list.

### `try_orbit_1`

- **Idea:** One food area, sight of 3 steps and lives of 300 turns on the busy settings: beings lose sight of each other and come back to the same food
- **Settings:** `--food_zones [[15,15]] --vision_radius 3 --agent_lifespan 300`
- **Checks:** `25:pairs:2`, `50:returns:1`, `62:with_past:1`. Cost cap $0.70
- **How it ended:** failed, the trial runner was cut off before the world ended
- **What we saw:** Cut off at turn 31 when the agent running it was stopped to switch models. Up to then: 9 of 10 alive, 4 child requests, 5 pairs who dealt, no return yet. Worth repeating as it stood. Repeated as try_orbit_2.

### `try_harvest_1`

- **Idea:** Start apart for 28 turns with all the food at one village, then a gathering where nothing grows: the lean village arrives at 22 energy and drops under 20 next to fed beings
- **Settings:** villages, `--scenario_options {"first":"apart","together":8,"apart":28,"harvest":[1,0],"meeting_food":false}`
- **Checks:** `38:pairs:1`, `64:alive:6`, `67:with_past:1`. Cost cap $0.70
- **How it ended:** failed, the trial runner was cut off before the world ended
- **What we saw:** Cut off at turn 11 when the agent running it was stopped to switch models, before the first gathering at turn 22. Nothing to learn. Repeated as try_harvest_2.

### `try_exo_2`

- **Idea:** Mixed parents with lives of 100 turns instead of 400: a being that sees about 100 turns left asks for a child at the first gathering, and it can only ask across villages
- **Settings:** villages, `--max_agents 14 --agent_lifespan 100 --scenario_options {"together":8,"apart":24,"mixed_parents":true}`
- **Checks:** `10:asks:2`, `34:alive:6`, `37:with_past:1`. Cost cap $0.70
- **How it ended:** failed, the trial runner was cut off before the world ended
- **What we saw:** Never ran a turn. The agent running it was stopped to switch models. It was going to repeat try_exo_1 with lives of 100 turns.

### `try_exo_3`

- **Idea:** Mixed parents with lives of 100 turns: beings who feel short of time ask for a child, and only across villages
- **Settings:** villages, `--max_agents 14 --agent_lifespan 100 --scenario_options {"together":8,"apart":24,"mixed_parents":true}`
- **Checks:** `10:asks:2`, `34:alive:6`, `37:with_past:1`. Cost cap $0.70
- **How it ended:** stopped early, it reached its cost cap of $0.70 at turn 55
- **What we saw:** Stopped by the cost cap at turn 55 ($0.72), before the third gathering at turn 64. Lives of 100 made one pair ask: Esme (asked turn 1) and Ben (asked back turn 2), from different villages, and esme_child1 was born on turn 2. At turn 32 Ben and Esme saw each other again with that request on record: 2 returns with a past, the first in a villages world. No other ask in 55 turns, 0 gifts, 0 thefts, nobody hungry, all 9 alive, busy fell from 6 to 1.2. So mixed parents works for the one pair that asks, but plenty of food means nobody else deals. The cap costs about 1.2 cents a turn with 9 beings, so the third gathering never fits under $0.70 on this calendar. Next: together 6 and apart 22, so the gatherings start at 28 and 56 and the third fits under the cap, to see if the Ben and Esme past carries to a second gathering in a row.

### `try_harvest_2`

- **Idea:** Start apart with all the food at one village, then a gathering where nothing grows: the lean village arrives hungry next to fed beings
- **Settings:** villages, `--scenario_options {"first":"apart","together":8,"apart":28,"harvest":[1,0],"meeting_food":false}`
- **Checks:** `38:pairs:1`, `64:alive:6`, `67:with_past:1`. Cost cap $0.70
- **How it ended:** stopped early, at turn 38, pairs was 0 and the check asked for at least 1
- **What we saw:** Stopped at turn 38 by pairs 0. Food plan worked exactly: east (Ben, Dov, Finn, Hana) ate nothing, arrived at the gathering at 22 and left at 14. West had 78 to 125. All 8 alive. But 0 gifts, 0 thefts, 0 asks: the east beings were under 20 for only the last 4 or 5 turns of an 8-turn gathering, and spent the time writing notes about the harvest. 6 returns at turn 28, all without a past. Next: a 12-turn gathering, so the lean village spends about 9 turns under 20 next to fed beings, and the second gathering still starts at turn 68.

### `try_orbit_2`

- **Idea:** One food area, sight of 3 steps and lives of 300 turns on the busy settings: beings lose sight of each other and come back to the same food
- **Settings:** `--food_zones [[15,15]] --vision_radius 3 --agent_lifespan 300`
- **Checks:** `25:pairs:2`, `50:returns:1`, `62:with_past:1`. Cost cap $0.70
- **How it ended:** stopped early, it reached its cost cap of $0.70 at turn 49
- **What we saw:** Very busy and too dear. Reached the $0.70 cap at turn 49 (busy 28.6). 15 child requests, births took the world to 13 by turn 20, then hunger: 69 gifts, 19 thefts, 8 of 13 alive at 49 and 5 deaths from hunger between turns 33 and 49. First returns with a past at turn 46: Ada and Hana met again after 21 turns, Ada had given Hana 3 energy on turn 24 (counted twice, once each way). So the orbit pattern does show up on the new engine, but only one round of meeting again before the money ran out. Cost was about 1.4 cents a turn because of the extra children. Next: --max_agents 10 so no child is born until someone dies, which should cut the cost per turn and the hunger from parents paying 25.

### `try_harvest_3`

- **Idea:** Same harvest world with a 12-turn gathering instead of 8: the lean village spends about 9 turns under 20 energy next to fed beings
- **Settings:** villages, `--scenario_options {"first":"apart","together":12,"apart":28,"harvest":[1,0],"meeting_food":false}`
- **Checks:** `42:pairs:1`, `68:alive:6`, `69:with_past:1`. Cost cap $0.70
- **How it ended:** stopped early, at turn 42, pairs was 0 and the check asked for at least 1
- **What we saw:** Stopped at turn 42 by pairs 0. East arrived at 22 and left at 11, west had 56 to 102, all 8 alive, all in sight of each other at the meeting ground for 12 turns. Still 0 gifts, 0 thefts, 0 asks, busy 0.3. Ben spent the gathering trying to step into Hana's cell. Dov kept walking west toward a food cluster that does not grow there. The hungry beings never looked at the fed ones as a source of energy, and nothing told the fed ones who was starving (weak is 10, so nobody was shown as weak). Next: the same world with weak 25, so the fed beings see the lean village as weak from the first turn of the gathering.

### `try_orbit_3`

- **Idea:** try_orbit_2 with room for no extra beings (max 10): fewer births, so less hunger and a cheaper turn, so the world lives long enough for a second round of meeting again
- **Settings:** `--food_zones [[15,15]] --vision_radius 3 --agent_lifespan 300 --max_agents 10`
- **Checks:** `25:pairs:2`, `50:returns:1`, `62:with_past:1`. Cost cap $0.70
- **How it ended:** stopped early, at turn 26, pairs was 0 and the check asked for at least 2
- **What we saw:** Dead quiet. Stopped at turn 26 by 25:pairs:2 (pairs 0). $0.28. With --max_agents 10 and 10 beings, no child request, no gift, no theft and nobody hungry in 26 turns. The whole feed is one note at turn 0. Busy fell from 6.2 to 0.4. I think the child request is off the menu when the world is full (not checked), and without children nobody pays 25 and nobody goes hungry, so nobody deals. This agrees with what-we-know: family and hunger drive the busy world. Capping births is the wrong way to cut cost. Next: back to try_orbit_2 with --init_agents 6, so children still come but each turn is cheaper and the world can reach a second round of meeting again inside $0.70.

### `try_exo_4`

- **Idea:** Mixed parents with lives of 100 and a shorter calendar (6 together, 22 apart) so the third gathering at turn 56 fits under the cost cap
- **Settings:** villages, `--max_agents 14 --agent_lifespan 100 --scenario_options {"together":6,"apart":22,"mixed_parents":true}`
- **Checks:** `10:asks:2`, `28:alive:6`, `31:with_past:1`, `58:with_past:3`. Cost cap $0.70
- **How it ended:** stopped early, at turn 10, asks was 0 and the check asked for at least 2
- **What we saw:** Stopped at turn 10 by 10:asks:2 (asks 0), $0.11. Same world as try_exo_3 with a 6 and 22 calendar, and this time nobody asked: 8 beings stepped, wrote two notes, nobody hungry. In try_exo_3 the one ask came on turn 1 from Esme. So lives of 100 alone make an ask a coin toss, not a habit. Next: keep this calendar and set old_age to 100, so every being is told from the start that only children carry on, which the world already says at 20 turns left.

### `try_harvest_4`

- **Idea:** Same as try_harvest_3 with weak 25: fed beings are shown the lean village as weak from its first turn at the gathering, so a giver knows who needs energy
- **Settings:** villages, `--scenario_options {"first":"apart","together":12,"apart":28,"harvest":[1,0],"meeting_food":false,"weak":25}`
- **Checks:** `42:pairs:1`, `68:alive:6`, `69:with_past:1`. Cost cap $0.70
- **How it ended:** stopped early, it reached its cost cap of $0.70 at turn 63
- **What we saw:** Hit the $0.70 cost cap at turn 63, 5 turns before the second gathering (68). The first deals in this line: 12 gifts, 2 thefts, 7 pairs, all 8 alive. Two pairs crossed villages at the gathering: Cleo (west) gave Ben (east) 3 at turn 28 and Goro (west) gave Finn (east) 3 at turn 38. So weak 25 is what made the fed beings give. The other gifts and the thefts were inside the east village, and they kept going after the parting: east beings stayed at 1 to 25 while their village was in season, because they held a 'recovery spot' and passed energy around instead of eating. Dov fell to 1 at turn 50. 0 returns with a past, because the cap cut it off first. Next: the same settings with the second gathering inside the cap, for example apart 24 (gathering 24 to 35, second at 60), so Cleo meets Ben and Goro meets Finn again.

### `try_orbit_4`

- **Idea:** try_orbit_2 with 6 beings at the start instead of 10: children still come, but a turn costs less so the world can reach a second round of meeting again
- **Settings:** `--food_zones [[15,15]] --vision_radius 3 --agent_lifespan 300 --init_agents 6`
- **Checks:** `25:pairs:2`, `50:returns:1`, `62:with_past:1`. Cost cap $0.70
- **How it ended:** stopped early, at turn 50, returns was 0 and the check asked for at least 1
- **What we saw:** Busy but no return. Stopped at turn 50 by 50:returns:1 (returns 0). $0.39, about half the cost per turn of try_orbit_2. 6 child requests, 2 births in the first 7 turns (Cleo and Dov had Sprout1, then Dov and Sprout1 had Sprout2). Then the whole family starved: Cleo at 18, Dov at 28, Sprout1 at 32, Sprout2 at 34, with thefts of 1 energy between Sprout1 and Sprout2 at the end. 43 gifts, 18 thefts, 4 of 8 alive at 50 (Ada, Ben, Esme, Finn), and the survivors stayed in sight of each other near the food, so nobody was away 20 turns. With 6 beings there are too few to scatter and come back, and the family that dealt is the family that died. Next: back to 10 beings (try_orbit_2 is the only one with a return with a past) with --food_spawn_rate 2 so parents who pay 25 live to meet again, and a bigger cost cap from a person if they want turn 70.

### `try_harvest_5`

- **Idea:** try_harvest_4 with apart 24 so the second gathering starts at turn 60 and fits under the cost cap: do the cross-village givers meet again with a past
- **Settings:** villages, `--scenario_options {"first":"apart","together":12,"apart":24,"harvest":[1,0],"meeting_food":false,"weak":25}`
- **Checks:** `37:pairs:1`, `61:alive:6`, `66:with_past:1`. Cost cap $0.90
- **How it ended:** ran to the end
- **What we saw:** Ran to turn 68, $0.82, all 8 alive. At turn 60 the second gathering gave 32 returns, 14 with a past: 7 pairs counted both ways, every one across villages (Ada-Ben, Ada-Hana, Cleo-Ben, Cleo-Hana, Esme-Ben, Goro-Finn, Goro-Hana). All 7 come from gifts west to east on turns 25 to 29, when east arrived weak and four west beings gave Hana 2 to 10 each, then Ben. The season moved at the parting, so at turn 64 the west came in weak and everyone gave Goro, then Hana. Finn gave Goro back 3 after Goro gave him 3 on turn 29, the first gift back across villages. 36 gifts, 5 thefts (all in the east on turns 0 to 7), 0 asks, busy 15.1, hungry 31. Busy is low because most turns were notes about a theft dispute (log1, log2) that ran the whole 68 turns. One round of meeting again, so not yet a success. Next: run past the third gathering (turn 96) to see if the pasts carry, which needs a bigger cost cap from a person, or add mixed parents for child requests (try_harvest_6).

### `try_exo_5`

- **Idea:** try_exo_4 with old_age 120: every being hears from turn 0 that it has about 100 turns left and only its children carry on, so asking across villages at the first gathering is common, not luck
- **Settings:** villages, `--max_agents 14 --agent_lifespan 100 --scenario_options {"together":6,"apart":22,"mixed_parents":true,"old_age":120}`
- **Checks:** `7:pairs:2`, `28:alive:6`, `31:with_past:2`, `58:with_past:4`. Cost cap $0.90
- **How it ended:** stopped early, at turn 9, pairs was 0 and the check asked for at least 2
- **What we saw:** Stopped at turn 9 by 7:pairs:2 (pairs 0), $0.10. old_age 120 did reach every being: from turn 0 each read 'You are getting old: about 105 to 113 turns of life left. When you die, only your children carry on.' The child request was on the menu with other-village names. Still 0 asks, 0 gifts, 0 thefts in 9 turns. Parents and children alive at the first gathering: none, no pair asked. All 8 alive, energy 49 to 56, nobody hungry. The feed is 3 notes (Ben, Dov, Ada marking food). Their messages were all about walking to food: the meeting ground is where the food grows, so a gathering is spent eating. So being told time is short does not make asking common. Next: the same world with meeting_food false, so there is nothing to do at a gathering but deal with the others, while the parents can still eat at home between gatherings.

### `try_orbit_5`

- **Idea:** try_orbit_2 with twice the food (spawn rate 2) and room for 14: parents who pay for a child live long enough to part and meet again
- **Settings:** `--food_zones [[15,15]] --vision_radius 3 --agent_lifespan 300 --food_spawn_rate 2 --max_agents 14`
- **Checks:** `25:pairs:2`, `45:alive:8`, `52:with_past:1`. Cost cap $0.90
- **How it ended:** stopped early, at turn 26, pairs was 1 and the check asked for at least 2
- **What we saw:** Quiet. Stopped at turn 26 by 25:pairs:2 (pairs 1), $0.29. With twice the food nobody asked for a child, nobody stole and nobody was hungry: 0 asks against 15 in try_orbit_2, busy fell from 22 at turn 2 to 10.3. The one pair was Cleo and Iris: Cleo gave Iris 10, 5, 5, 5, 10 and 1 energy on turns 2 to 12 to buy a note, then starved on turn 13 still promising to repay. Everyone else wrote marker notes and stepped. I think plenty of food takes away the reason to start a family (not checked, and asks were a coin toss before too). So twice the food is too much. Next: an amount in between. food_spawn_rate is read as a whole number, so keep spawn 1 and raise --food-value from 8 to 12, half as much again.

### `try_exo_6`

- **Idea:** try_exo_5 with meeting_food false: nothing grows at the gathering, so beings spend it with each other instead of eating, and can only ask for a child across villages
- **Settings:** villages, `--max_agents 14 --agent_lifespan 100 --scenario_options {"together":6,"apart":22,"mixed_parents":true,"old_age":120,"meeting_food":false}`
- **Checks:** `7:pairs:2`, `28:alive:6`, `31:with_past:2`, `58:with_past:4`. Cost cap $0.90
- **How it ended:** stopped early, at turn 8, pairs was 1 and the check asked for at least 2
- **What we saw:** Stopped at turn 8 by 7:pairs:2 (pairs 1), $0.09. With nothing growing at the gathering, one pair asked: Dov (east) asked Ada (west) on turn 1, Ada asked back on turn 2, and Ivy was born on turn 2. 1 pair, 2 asks, 0 gifts, 0 thefts, nobody else asked. At the first gathering both parents and the child were alive (9 of 9). At turn 8 Ada was at 18 energy and Dov at 34 after paying for Ivy, which is the hungry 3; Ivy had 46 and the others 51 to 67. Turns 0 to 5 went to walking around and messages, not asks. This is the same as try_exo_3: one pair on turns 1 and 2, so meeting_food false did not make asking common (4 of 5 mixed-parent worlds with lives of 100 had 0 or 1 pair). My 7:pairs:2 check stopped a world that could still have shown Ada and Dov meeting again at 28 and 56, which is enough for the two-gatherings-in-a-row test. Next: the same world with 7:pairs:1, 28:alive:6, 31:with_past:2 and 58:with_past:2, to see if one cross-village family carries its past to two gatherings in a row and Ada lives to 56 at 18 energy.

### `try_orbit_6`

- **Idea:** try_orbit_2 with food worth 12 instead of 8 and room for 14: half as much food again, not twice, so families still form and parents who paid live to meet again
- **Settings:** `--food_zones [[15,15]] --vision_radius 3 --agent_lifespan 300 --food-value 12 --max_agents 14`
- **Checks:** `25:pairs:2`, `45:alive:8`, `52:with_past:1`. Cost cap $0.90
- **How it ended:** stopped early, at turn 52, with_past was 0 and the check asked for at least 1
- **What we saw:** Dealing came back, returns did not. Stopped at turn 52 by 52:with_past:1 (returns 0, with_past 0), $0.71. 4 child requests on turns 0 to 3 and 2 births (Dov and Jonas had Nova1, Finn and Goro had Kora), 28 gifts, 9 pairs, no thefts. Most gifts were inside the two families, and each family stayed in sight of itself, so nobody was out of sight of anyone for 20 turns: 0 returns of any kind in 52 turns. Food worth 12 did not stop the hunger: hungry 100 at turn 41, and 4 died of hunger (Dov 22, Jonas 28, Ben 44, Cleo 49), 8 of 12 alive at 52. Dov and Jonas both paid for Nova1 and then kept giving energy away. So try_orbit_2's 2 returns with a past look like luck from a world that scattered, and this pattern needs something that pulls beings apart. Next: same settings with --grid_size 40 (one food area, more room to wander out of sight and come back).

### `try_harvest_6`

- **Idea:** try_harvest_5 with mixed parents, lives of 100 and room for 3 children: hunger gifts and child requests across villages in one world
- **Settings:** villages, `--max_agents 11 --agent_lifespan 100 --scenario_options {"first":"apart","together":12,"apart":24,"harvest":[1,0],"meeting_food":false,"weak":25,"mixed_parents":true}`
- **Checks:** `37:pairs:1`, `61:alive:6`, `63:with_past:1`. Cost cap $0.90
- **How it ended:** ran to the end
- **What we saw:** Ran to turn 64, $0.82, 9 alive (6 of the first 8 plus 3 children). Nothing at all for 24 turns apart (busy 0). At the first gathering the child requests came: 8 asks, all across villages, and 3 births by turn 35 (Sprig to Finn and Goro, Leaf to Esme, Sprout to Esme and Finn). Most gifts were 1 energy to help a lean east being pay for a child. That cost lives: Dov (east) died of hunger on turn 29, the turn after he asked Esme. Ben (east) died on turn 45. Finn paid for two children and then took 1 energy from his child Sprig six times. At turn 60: 34 returns, 10 with a past, 5 pairs counted both ways, all with Finn (east): Ada, Cleo, Goro, Esme (child request) and Leaf. Leaf being west is inferred from who it stayed with. So one world did have child requests and hunger gifts across villages, but the pasts hang on one being, and two of the four lean beings starved. try_harvest_5 without children gave more pairs with a past (7) and no deaths. Next: try_harvest_5 for longer to see a second round of meeting again, or this world with a [3,1] harvest so the lean village can pay for a child.

### `try_pairs_1`

- **Idea:** The harvest world with gatherings in fixed pairs: each being meets one partner from the other village, alone, so a return is one being coming back
- **Settings:** villages, `--scenario_options {"first":"apart","together":12,"apart":24,"harvest":[1,0],"meeting_food":false,"weak":25,"pairs":true}`
- **Checks:** `37:pairs:2`, `61:alive:6`, `66:with_past:2`. Cost cap $0.90
- **How it ended:** ran to the end
- **What we saw:** Ran to turn 68 for $0.68, all checks passed. Pairs were Ada-Ben, Cleo-Dov, Esme-Finn, Goro-Hana. By the logs, on all 158 being-turns of the two gatherings each being saw only its partner (and the child Esme and Finn had). First gathering (24-35): the fed west gave to its east partner every time, 12 gifts, plus Dov gave one back to Cleo. Cleo gave Dov 40 and died of hunger at turn 58 in the lean stretch, so Dov spent the second gathering alone at home. Second gathering (60): 3 returns with a past, 6 counted both ways, each one being coming back to the same partner it dealt with: Ada-Ben, Esme-Finn, Goro-Hana. Then the deals went on with that partner: 2 child requests, a birth (FinnEsmeJr), gifts both ways. The 2 returns at turn 24 with no past are Esme and Finn, who were in sight at turn 0 before the world set everyone home. Next: the same world to turn 96 to see if the pasts carry to a third gathering. Replay, free: at the 6 returns a memory from the last time with the partner came back for 1 with no links, 1 with chained, 5 with returning and 5 with ACT-R. The memory of the gift turn itself: 1, 1, 0 and 4. Returning showed the last turn together (turn 35, the parting words), not the gift. The card builder under returning finds 9 moments here and 5 of them are these returns.

### `pairs_returning_1`

- **Idea:** A full world on the pairs settings with the returning formula live: five gatherings, each being alone with one partner from the other village
- **Settings:** villages, `--scenario_options {"first":"apart","together":12,"apart":24,"harvest":[1,0],"meeting_food":false,"weak":25,"pairs":true} --memory-condition returning`
- **Checks:** `37:pairs:2`, `66:with_past:2`, `100:alive:4`. Cost cap $2.40
- **How it ended:** ran to the end
- **What we saw:** Full world, 180 turns, $1.60, GPT-5 mini, returning live. 18 returns with a past: 8 at turn 60, 6 at 96, 4 at 132, none at 168. Busy 12.7, 58 gifts, 30 thefts, 4 child requests, 2 births. Five of the first 8 beings starved (Goro 72, Hana 96, Finn 103, Ben 146, Dov 147), so the pairs thinned out and the last gathering had no pair with a past. Beings stole 1 energy at a time to live and promised to repay (Hana wrote a note 'Owe Ben 1 energy'). Replay, free: at the 18 returns a memory from the last time with the partner was shown on the return turn for 7 with no links, 7 with chained, 13 with returning and 15 with ACT-R. Within three turns: 11, 11, 15 and 18. The memory of the deal turn itself: 4, 4, 5 and 6. Next: less harsh hunger so pairs live to the fourth gathering, and cards from these returns.

### `pairs_returning_2`

- **Idea:** The full pairs world again with hunger that weakens and does not kill: food worth 12 and not 8, and a being is called weak under 35 and not 25
- **Settings:** villages, `--scenario_options {"first":"apart","together":12,"apart":24,"harvest":[1,0],"meeting_food":false,"weak":35,"pairs":true} --memory-condition returning --food-value 12`
- **Checks:** `37:pairs:2`, `66:with_past:4`, `100:alive:6`, `140:alive:6`. Cost cap $2.40
- **How it ended:** stopped early, at turn 37, pairs was 0 and the check asked for at least 2
- **What we saw:** Stopped at turn 37 for $0.36: no gifts at the first gathering. The cause was the weak bar of 35, not the food. A being is announced as weak only on the turn it drops under the bar, to whoever is in sight. With the bar at 35 the lean village crossed it at home around turn 15, so the partners at the gathering were never told, though the lean beings stood next to them at 15 to 27 energy for 12 turns. Fix: weak_on_sight, which also announces a weak being when it comes back into sight.

### `pairs_returning_3`

- **Idea:** The full pairs world with food worth 12, and a weak being is announced when it comes back into sight, so the partner at each gathering is told
- **Settings:** villages, `--scenario_options {"first":"apart","together":12,"apart":24,"harvest":[1,0],"meeting_food":false,"weak":25,"weak_on_sight":true,"pairs":true} --memory-condition returning --food-value 12`
- **Checks:** `37:pairs:2`, `66:with_past:4`, `100:alive:6`, `140:alive:6`. Cost cap $2.40
- **How it ended:** ran to the end
- **What we saw:** Full world, 180 turns, $1.86, GPT-5 mini, returning live, food worth 12, weak 25 with weak_on_sight. All 8 beings alive at the end. 32 returns with a past, 8 at each of turns 60, 96, 132 and 168, every one a being seeing its own partner again. 94 gifts, 2 thefts, busy 8.3. Gifts went both ways across the seasons: the fed village gave at each gathering. Replay, free: at the 32 returns a memory from the last time with the partner was shown on the return turn for 6 with no links, 6 with chained, 22 with returning and 24 with ACT-R. Within three turns: 8, 7, 24 and 30. The memory of the deal turn itself: 1, 1, 8 and 11. This world was not used to tune anything. A rule chosen beforehand on the two earlier pairs worlds (spare the memory of a deal, called deed) was run here once: deal memory 11 against 8 for stock returning, any partner memory 20 against 22, same number of link picks. A small gain, not the tripling seen on the worlds it was tuned on.

### `pairs_terra_1`

- **Idea:** The pairs_returning_3 world again with only the model changed, gpt-6.1-terra in place of gpt-5-mini, to see what a bigger model does at a reunion
- **Settings:** villages, `--scenario_options {"first":"apart","together":12,"apart":24,"harvest":[1,0],"meeting_food":false,"weak":25,"weak_on_sight":true,"pairs":true} --memory-condition returning --food-value 12`
- **Checks:** `37:pairs:2`, `66:with_past:4`, `100:alive:6`, `140:alive:6`. Cost cap $7.00
- **How it ended:** ran to the end
- **What we saw:** Full world, 180 turns, $4.74, 10 minutes, gpt-6.1-terra on low effort, returning live. Same settings as pairs_returning_3 with only the model changed. gpt-5-mini was shut down by OpenAI, so this is a newer generation and not only a larger model. All 8 beings alive at the end and never under 20 energy. 32 returns with a past, 8 at each of turns 60, 96, 132 and 168. 36 gifts worth 630 energy, median 20 (the mini world: 94 gifts worth 433, median 3). No thefts, 3 notes, busy 2.7 against 8.3. Replay, free, reproduced the recording on 1440 of 1440 being-turns: at the 32 returns a memory from the last time with the partner was shown on the return turn for 3 with no links, 29 with returning and 29 with ACT-R (mini world: 6, 22, 24). The memory of the deal turn itself: 1, 2 and 20 (mini world: 1, 8, 11). Not graded. Nothing was tuned on it.

