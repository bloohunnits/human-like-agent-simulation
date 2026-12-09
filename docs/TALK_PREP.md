# Getting ready for the final talk

Written 2026-12-05 from the rubric, for our slot on December 10. This is the first revision. The deck and this page change as we try things. The deck is at https://claude.ai/artifact/QhCtmJsYRFK5vzFQMjfM4Y (Andre shares access and exports the file to submit). The questions to practice are in [STUDY_GUIDE.md](STUDY_GUIDE.md). The history is in [TIMELINE.md](TIMELINE.md) and every world is in [WORLD_LOG.md](WORLD_LOG.md).

## The story in five lines

1. People are reminded by who they see. We built a memory that does this for LLM agents.
2. Testing it needs a world where beings build a history, part and meet again. TerraLingua gives none of that out of the box.
3. So most of the project was tuning the world. Every setting changed what happened, and real social behavior emerged.
4. Graded blind on our first 30 worlds, the linked memory lost 5 to 9. Two reasons: only three memories fit, and those worlds gave stakes or reunions, never both.
5. Staged one partner at a time, we got both, and a memory of the partner came back at 35 of 50 returns against 13 with no links. The first grades there are even, 7 against 8, and the linked memory won 4 of 4 when it was the gift at a return. We list what to try.

## The timeline in four beats

From the team meeting on December 8. After the approach, the talk (slides 7 to 18) is told as a timeline with four beats. Slide 7 shows the four beats with their dates. Each slide after it names its beat in the small line above the title, for example "Timeline 3 · why it did not work well · the grades". The order follows what happened: we tuned and graded, the grades came back against us, we found two reasons, and we fixed one of them this week. What an outsider would ask is in [QA_CHEAT_SHEET.md](QA_CHEAT_SHEET.md).

**1. What emerged, and what a bigger model did (slide 8, set up by slide 6)**

- **The smallest model, `gpt-5-nano` (Oct 26).** A step on 99 of 100 turns. Nobody spoke. 14 of 15 deaths were hunger, often beside food. Pushed with hints it said "hi" and "moving": 37 in 100 messages were different from each other.
- **A bigger model, `gpt-5-mini` (Nov 2).** With the paper's own wording it spoke on 94 of 100 turns and 86 in 100 messages were different. Deals to split food, claims on ground, 4.6 notes left in 100 turns.
- **What it did not change.** Mini almost never gave or stole (0.3 in 100 turns). One world invented a ritual at a well, guarded it, and 9 starved. Bigger meant more talk, not more stakes.
- **The paper's own runs.** Its script names DeepSeek-R1 at 32 billion parameters, a reasoning model run on their machines. 98 in 100 messages different, 9 notes in 100 turns, a paragraph of reasoning each turn without being asked.
- **Where the stakes came from.** The rules. Food worth 8 gave 26 gifts, 28 thefts and 30 child requests. Then debt, property, meeting spots and guarding a birth appeared.
- **We never ran anything larger than Mini.** A Mini world costs $2 to $4. Nano on medium effort took 10.5 hours.

**2. What we tried (slide 9 the world, slides 10 and 11 the grader we built)**

| When | What | What it gave |
| --- | --- | --- |
| Oct 28 to 30 | Smaller map, longer sight, personas, hints | Someone in view on 86 of 100 turns, from 18. Each hint showed up as its own artifact |
| Nov 2 | The paper's wording on Mini | Real talk, almost no giving |
| Nov 10 to 23 | Newer engine: scarce food, families, a being told who gave to it or stole from it | Stakes. Over 100 gifts and thefts a world |
| Nov 24 to 27 | Our formula, `returning` | On replay the old memory came back at 52 of 97 reunions, 14 with no links. Live there were too few reunions |
| Nov 28 to Dec 1 | Two villages on a calendar | 88 returns and 1 gift |
| Dec 5 | 20 short trials, the harvest | 14 returns with a past in 68 turns, all at once, and the gift never came back |
| Dec 5 to 7 | Gatherings in pairs | 18 and 32 returns with a past. A memory of the partner at 35 of 50, 13 with no links |
| Dec 5 to 7 | Ben's two walled sectors with a move every 30 turns | Busy at 15.8 and 4 returns with a past in 120 turns ([SECTORS.md](SECTORS.md)) |

The grader is part of what we tried. Slide 10 is how it works: record every turn, replay five formulas, keep the moments where a link pushed a recent memory out, keep only the fair ones (115 cards became 30), then grade blind. Slide 11 is one real card.

The formulas are on slide 4, one per card, with all three written out on a backup slide.

**3. Why it did not work well (slide 12 the grades, slide 13 the memory, slide 14 the world)**

- **The grades.** The linked memory lost 5 to 9, and no two graders agreed on more than 9 of 23 scenes.
- **Reason one, three slots.** A memory stops being shown after about 10 turns. It is forgotten after 40 to 60. So an old memory has to beat three fresh ones.
- **Reason two, the world.** Beings who deal with each other stay together. The ones who come back are strangers. 27 of 30 worlds have no return with a past.
- **The stock link (IF ASKED).** The newest memory of a being has the strongest link on 99 of 100 turns, so links bring back what was just seen.
- **Even staged (IF ASKED on slide 15).** Our formula brings back the parting words more often than the deal. The memory of the gift itself came back at 13 of 50 returns. Four beings gave back with no old gift in the prompt, so we cannot say the memory caused it.

**4. What could be improved (slide 15 the fix we ran, slide 16 the first grades on it, slide 17 what did not get done, slide 18 what is left)**

- Already done: reunions staged one partner at a time. 18 and 32 returns with a past, and a memory of the partner at 35 of 50 against 13.
- First grades on the staged returns (slide 16). Andre only, 18 of 54 scenes: linked 7, recent 8, same 3. Every win is at a return. Where the linked memory is the gift itself it won 4 of 4. Where it is another turn with the partner it won 3 of 10. Away from a return it won 0 of 4.
- How a linked memory gets back in (slide 16). On the 61 pair cards from returns the linked memory was 25 turns old, and 60 of 61 still scored above the cutoff alone. They had lost their slot. The link lifts the score from 0.45 to 0.74.
- Finish grading them (`pairs_v1`). Ben and Ryan have 62 cards each.
- What a being does after it remembers (backup slide). The free checks do not show an effect. Replies reuse words from the linked memory on 13 of 45 turns against 5 for the memory it pushed out, but unshown memories of the same meeting match as often (12 of 93 against 10 of 62). Giving did not go up (1 of 9 against 4 of 15). The test that settles it is the same turn run with and without the memory, about 300 calls. Not run.
- Keep the memory of the deal and not the parting words. A first rule gave 11 of 32 against 8 on a world it had not seen.
- Longer lives and longer worlds, so a past can build before a parting.
- A bigger model than Mini.
- A simulation that starts agents with relationships.
- A sharper question for graders, since they do not agree.
- A test of what a being does after it remembers.

**Updating the results while we grade**

1. Grade at http://127.0.0.1:5057/rescued?set=pairs_v1 after `make grade`.
2. `make share-grades NAME=yourname` puts your grades in `shared_grading/`. Push it.
3. Anyone: `git pull`, then `make results SET=pairs_v1`.
4. The numbers go on slide 16 (the table and the two examples), slide 17 rows one and two, and slide 18 "Today". Then the same lines in this file and in [STUDY_GUIDE.md](STUDY_GUIDE.md).

## The rubric, line by line

| Rubric line | Points | Where we earn it | What to do |
| --- | --- | --- | --- |
| Under 15 minutes | 20 | The scripts in the speaker notes add up to about 14:25 | Rehearse twice with a timer. Stop at 14:30 whatever happens |
| Everyone present and takes part | 20 | Each of us speaks on at least four slides | Be there. The speaker's name is on every slide and in the notes |
| Remind us of the goal, short | 10 | Slide 2 | Under a minute |
| Final approach and how we arrived at it | 20 | Slides 3 to 6 (the memory, its formulas and the world it needs), 7 to 11 (the timeline: what emerged, what we tried and the grader we built), 15 and 16 (the staged reunions and the first grades on them) | Say what goes in and what comes out before any formula |
| Explain every chart, give takeaways | part of the 20 | Slides 5, 8, 9, 12, 13, 14, 15 and 16 | Say what the rows, bars and axes are before the takeaway |
| What did not get done and why | 10 | Slides 17 and 18 | Six rows, each with a reason. Then what is left to try |
| Demonstration with inputs and outputs | 10 | Slide 5, and the grader on slides 10 and 11 | One real turn. Name the input, the scores and the output |
| Answer technical questions | 10 | [STUDY_GUIDE.md](STUDY_GUIDE.md) | Each of us owns an area. Pass a question by name |

Also asked: submit the deck file by the morning of December 10, one per group. Label who speaks on which part (done, on each slide and in the notes). If we change the deck after presenting, mark the changes in color.

## Run of show

The speaker split is a draft. Swap parts freely, then change the name on the slide and in the notes. Each slide's notes hold a script counted at 150 words a minute, and extra facts under "IF ASKED".

| # | Slide | Who | Time | The sentence that must land |
| --- | --- | --- | --- | --- |
| 1 | Title | Andre | 0:15 | Does seeing someone again bring back the right memory? |
| 2 | The goal | Andre | 0:45 | People are reminded by who they see. Agents are not |
| 3 | What goes in and what comes out | Ben | 1:10 | The memory takes the scene and gives back three memories. The model takes one prompt and gives back one action and one message |
| 4 | Two ways a memory can come to mind, with the formulas | Andre | 1:00 | It fits the moment and is fresh, or it is linked to someone in view. A link has to push another memory out |
| 5 | One real turn | Andre | 1:20 | Seeing Dov lifted two 39-turn-old memories from 0.18 to 0.70. All they held was a hello |
| 6 | What the claim needs from a world | Ben | 0:50 | A history, a parting and a return. Out of the box the world gave none |
| 7 | The semester in four beats | Ben | 0:15 | What emerged, what we tried, why it did not work well, what could be improved |
| 8 | Beat 1. What emerged, and what a bigger model changed | Ben | 1:00 | A bigger model brought real talk. Debt, property, meetings and family came from the rules |
| 9 | Beat 2. Tuning the world | Ben | 0:55 | Every setting moved the world. None gave history and reunions together |
| 10 | Beat 2. How the grader works | Ryan | 0:30 | Record, replay five formulas, keep the swaps, keep the fair ones, grade blind |
| 11 | Beat 2. What a grader sees | Ryan | 0:40 | A scene, two memories, one question. The grader cannot tell which memory is the linked one |
| 12 | Beat 3. The result | Ryan | 1:10 | On our first 30 worlds the linked memory lost 5 to 9, and no two graders agreed on more than 9 of 23 |
| 13 | Beat 3. Why: three slots | Andre | 0:50 | Three slots fill in 10 turns. Forgetting takes 40 |
| 14 | Beat 3. Why: stakes or reunions, never both | Ben | 0:50 | 27 of 30 worlds have no return with a past. The most in a busy world is 4 |
| 15 | Beat 4. Staged one partner at a time, we got both | Ben | 0:50 | Returns with a past went from 4 to 18 and 32. A memory of the partner came back at 35 of 50, against 13 with no links |
| 16 | Beat 4. Where the linked memory wins | Andre | 0:50 | The first grades are even, 7 against 8. Every win is at a return, and when the memory is the gift it won 4 of 4 |
| 17 | Beat 4. Not done, and why | Ryan | 0:35 | The memory and the grading work. The world they need arrived this week, and its grading has just started |
| 18 | Beat 4. What is left to try | Ryan | 0:40 | Finish grading the staged returns, then longer lives, a bigger model, another simulation, and the same turn with and without the memory |
| 19 | Questions | All | | |

Total about 14:25: Andre 5:00, Ben 5:50, Ryan 3:35. Backups after slide 19: the system, the stack, a real prompt and reply, the three formulas written out, all ten formulas, replay numbers, what beings did next, cost and scale.

Why this order: the grades (12) come before the two reasons (13 and 14), and the world reason sits right before its fix (15) and the first grades on that fix (16). Ben's seven slides are the most of anyone. Slide 7 or 14 can go to Andre or Ryan.

Handoffs: say the next person's name. "Ben will show what the claim needs from a world." The speaker changes after slides 2, 3, 5, 9, 12, 13, 15 and 16. It counts as taking part and it saves time.

## What all three of us must be able to explain

1. **The idea.** Seeing a person should pull back a memory about them, even an old one.
2. **The claim.** A memory brought back by a link helps more than the recent memory it pushes out.
3. **The score.** Direct score is similarity times fade. Link score is cue strength times link strength. A memory keeps the larger. The top 3 above 0.15 go into the prompt.
4. **Fade.** From Hou, Tamoto and Miyashita (CHI 2024). It drops with time since the memory was last recalled, and each recall slows it.
5. **Links.** Each memory is tied to the people, places and things the sim says were there. They come from the sim's own tags, never from matching words in text.
6. **Crowd penalty.** A person tied to many memories spreads the pull thin, so each one gets less.
7. **Replay.** A recorded world holds every memory and score on every turn. Replay runs another formula over it with no model. It gives back the recorded picks exactly.
8. **Pair card.** Two memories, one linked and one pushed out, shown blind. "Which helps this being more right now?"
9. **Busy.** Turns in 100 that are a gift, a theft, a note or a child request. Under 5 is too quiet to grade.
10. **Return.** Seeing someone again after more than 20 turns.
11. **Return with a past.** A return where one of the two gave to, took from or asked the other for a child before they parted.
12. **The two clocks.** A memory stops being shown after about 10 turns. It is forgotten after 40 to 60.

## The numbers, and where each comes from

| Number | What it is | Slide | Command |
| --- | --- | --- | --- |
| 0.18 to 0.70, 0.18 to 0.69 | Iris's memories of turns 2 and 1, without the link and with it | 5 | `/world`, `returning_1`, Iris, turn 41 |
| 99, 18, 0, 14 of 15 | First long worlds: steps in 100 actions, turns in 100 with someone in view, messages, deaths from hunger | 6 | [WORLD_LOG.md](WORLD_LOG.md) era 1 |
| 18 to 86, 5 to 55 | Someone in view, and gifts and thefts a world, after the smaller map and longer sight | 9 | [WORLD_LOG.md](WORLD_LOG.md) era 2 |
| 13 and 1, then 26, 28 and 30 | Thefts and gifts with food worth 5. Gifts, thefts and child requests with food worth 8 | 9 | `make report RUNS="newengine_1 newengine_2"` |
| 4 to 88 | Returns with two food areas, then with villages on a calendar | 9 | `make report RUNS="newengine_3 villages_1"` |
| 37, 86, 98 | In 100 messages, how many are different from each other: Nano with our hints, Mini with the paper's wording, the paper's own runs | 8 | [WORLD_LOG.md](WORLD_LOG.md) era 3 |
| 0.1, 4.6, 9 and 5.7, 0.3, 5.7 | Notes left, and gifts plus thefts, in 100 turns, for the same three | 8 | [WORLD_LOG.md](WORLD_LOG.md) era 3 |
| 95 of 201 | Gifts that went to a child in the three busiest worlds (IF ASKED) | 8 | [INTEGRATION.md](INTEGRATION.md) |
| 134 and 6, 111 and 12, 24 and 72, 1 and 88 | Gifts plus thefts, and returns, in `returning_1`, `returning_2`, `villages_2`, `villages_1` | 14 | `make report` |
| 27 of 30 | Worlds with no return with a past | 14 | `make report RUNS="..."` |
| 0, 2, 0, 4 | Returns with a past in the four worlds on slide 14 | 14 | `make report` |
| 4, 18, 32 | Returns with a past: the best of the 30 earlier worlds, then `pairs_returning_1` and `pairs_returning_3` | 15 | `make report RUNS="pairs_returning_1 pairs_returning_3"` |
| 5 of 8, $1.60 | Beings that starved in `pairs_returning_1`, and its cost | 15 | `make report RUNS="pairs_returning_1 pairs_returning_3"` |
| 8 of 8, 94, $1.86 | Beings alive at the end of `pairs_returning_3`, its gifts, and its cost | 15 | `make report RUNS="pairs_returning_1 pairs_returning_3"` |
| 13 against 35 of 50 | Staged returns where a memory from the last time with the partner was shown on the return turn, no links against `returning`. ACT-R 39 | 15 and 18 | [WORLD_LOG.md](WORLD_LOG.md) Era 7 |
| 5 and 13 of 50 | Staged returns where the memory of the gift itself came back, no links and `returning` (IF ASKED) | 15 | [WORLD_LOG.md](WORLD_LOG.md) Era 7 |
| 5 against 9 | Scenes won by the linked memory against the recent one, of 25, on the earlier worlds | 12 | `make results` |
| 7 split, 3 same, 1 not shown | The other 11 scenes. Split means the three graders disagree | 12 | `make results` |
| 0.42 | Sign test on the 14 scenes with a winner | 12 | `make results` |
| 9 and 9 | Andre's picks, linked and recent | 12 | `make results` |
| 5 and 14 | Ryan's picks, linked and recent | 12 | `make results` |
| 4 and 7 | Ben's picks, linked and recent. 12 same or neither | 12 | `make results` |
| 8, 9 and 3 | Scenes where two graders gave the same answer: Andre and Ben (of 22), Andre and Ryan (of 23), Ben and Ryan (of 22) | 12 | `make results` |
| 5 of 14 | Ryan's picks for the recent memory where the reason given was "more recent" | 12 | `pairs_ryan.csv` |
| 115 to 30 | Cards before and after the fairness rules | 10 | [TIMELINE.md](TIMELINE.md) step 9 |
| 45, 8, 3 | In 100 memories, how many are shown at age 1, 6 to 10 and 21 to 30 turns | 13 | `make ages` |
| 82, 55, 13 | In 100, how many are still above the cutoff at 21 to 30, 31 to 40 and 41 to 60 turns | 13 | `make ages` |
| 0.32, 0.69, 0.70 | A near miss: an old memory without its link, with it, and the third slot | 13 | `/world`, `returning_2`, Child_AdaEsme2, turn 64 |
| 52 of 97 | Reunions where `returning` brought the old memory back on replay. No links 14, chained 13, ACT-R 31 | 18 | [TIMELINE.md](TIMELINE.md) step 7 |
| 7, 8, 3 of 18 | First grades on `pairs_v1`, Andre only, 18 of 54 scenes: linked, recent, about the same | 16, 17 and 18 | `make results SET=pairs_v1` |
| 4 of 4, 3 of 10, 0 of 4 | Scenes the linked memory won: at a return where it is the gift, at a return where it is another turn with the partner, not at a return | 16 | One-off check on December 8: the grades joined with the returns that `/world` lists |
| 25 turns, 60 of 61, 0.45 to 0.74 | The 61 pair cards from returns: median age of the linked memory, how many still scored above 0.15 alone, median score alone and with the link | 16 | One-off check on December 8 over the `pairs_v1` cards |
| 13 of 45 against 5, 10 of 62 against 12 of 93 | Replies that reuse three words in a row found only in the linked memory, against the memory it pushed out. Then per memory, against unshown memories of the same meeting | Backup | One-off check on December 8 over the logs of the two pairs worlds |
| 16 of 334 against 12 of 604 | Linked memories holding a place or a named thing found nowhere else in the prompt, and how often the being used it in its next three turns. Then the same for memories that were pushed out. All 2,268 turns in 43 worlds where a link put a memory in the prompt | Backup | One-off check on December 8 over the logs of every world |
| 1 of 9, 7 of 26, 4 of 15 | Gave to the partner within 3 turns of a return: gift memory shown, another memory of the partner shown, none shown | 17 and backup | The same check |
| 30, 10, $2 | Worlds, formulas, cost of one 300-turn world | 9 | [WORLD_LOG.md](WORLD_LOG.md) |
| 1,440, 2,900 and 280, 17 min, $1.86 | Model calls, tokens in and out per call, run time and cost of `pairs_returning_3` | Backup: the stack | `costs.csv` and `run_status.json` in that world's folder |
| Ada, turn 60 | A real prompt and reply at a staged reunion | Backup: a real prompt | `/world`, `pairs_returning_3`, Ada, turn 60 |

## Slide 5 in detail

Everyone should be able to walk this slide, because it is the demonstration.

- **Goes in.** World `returning_1`, turn 41, the `returning` formula. Iris sees Dov, Cleo and Ada. Dov says "Sorry, taking 1 energy from Jonas to avoid dying this turn. I'll repay at the meeting (0,-2)." Iris holds 41 memories. She last saw Dov 39 turns ago.
- **The recent memory (turn 40).** 0.63 alike and almost no fade. It scores 0.72 with or without links and takes the first slot.
- **The old memories (turns 2 and 1).** The turn 2 memory is 0.46 alike and has faded to 0.26, so its direct score is 0.12. Dov's pull after 39 turns away is 0.86. A 39-turn-old link passes 0.68. That gives a link score of 0.58 with no crowd penalty.
- **Score.** The larger of the two goes through the paper's recall formula, which keeps the order. So 0.58 becomes 0.70. Without the link the memory scores 0.18. Turn 1 goes the same way, 0.18 to 0.69.
- **What was pushed out.** The memories of turns 39 (0.69) and 26 (0.61). Without links the prompt would hold turns 40, 39 and 26.
- **Comes out.** The prompt holds turns 40, 2 and 1. Iris moves up and says "Moving north toward the food at (0,1). If meeting starts at (0,-2) without me, I can head there after grabbing it."
- **Takeaway.** The link did its job. But Iris and Dov had no history, so the best it could bring back was a hello from the first turns.
- **To show it live.** Run `make grade`, open http://127.0.0.1:5057/world, pick `returning_1`, click the line "Iris sees Dov again after 39 turns. They have no past." It needs the world on your machine: `make worlds RUNS=returning_1`. The slide is the plan. The live page is only if there is time.

## Before the day

- [ ] Agree on who speaks on which slide. Change the names on the slides and in the notes to match.
- [ ] Each of us reads [STUDY_GUIDE.md](STUDY_GUIDE.md) once and answers the "Test yourself" list out loud.
- [ ] Two timed run-throughs. Aim for 14:00.
- [x] Ben finishes his 18 cards. Done. `make results` is final and slide 12 shows it.
- [ ] All three grade the staged reunions (Andre has done 18 of 54 scenes): `make grade`, then http://127.0.0.1:5057/rescued?set=pairs_v1. Push with `make share-grades NAME=yourname`, which puts the grades in `shared_grading/`.
- [ ] Then run `make results SET=pairs_v1` and update slides 16, 17 and 18.
- [ ] If we try anything new before the 10th (a longer world, a bigger model), add it to slides 9, 17 and 18.
- [ ] Andre exports the deck (Share, then Export, PowerPoint or PDF) and submits it by the morning of December 10.
- [ ] If we show the live page, `make worlds RUNS=returning_1` on the laptop that presents.
- [ ] If anything changes after we present, mark it in color before resubmitting.
