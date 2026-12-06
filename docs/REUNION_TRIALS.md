# Reunion trials

Short tries at a world where beings deal with each other, part for more than 20 turns and meet again. Each one is stopped as soon as a check fails. This page is written by `make trials` from the records in `trials/`. Do not edit it by hand. How to run one: `.claude/skills/reunion-trial/SKILL.md`.

13 trials, $4.44 in all.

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

