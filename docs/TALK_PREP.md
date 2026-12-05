# Getting ready for the final talk

Written 2026-12-05 from the rubric. The deck is at https://claude.ai/artifact/QhCtmJsYRFK5vzFQMjfM4Y (Andre shares access and exports the file to submit). Every number below can be printed again with the command next to it. The plan behind the story is in [PITCH_PLAN.md](PITCH_PLAN.md), the history in [TIMELINE.md](TIMELINE.md).

## The rubric, line by line

| Rubric line | Points | Where we earn it | What to do |
| --- | --- | --- | --- |
| Under 15 minutes | 20 | The run of show adds up to 12:30 | Rehearse twice with a timer. Stop at 13:30 whatever happens |
| Everyone present and takes part | 20 | Each of us speaks on at least three slides | Be there. Speaker names are on every slide and in the notes |
| Remind us of the goal, short | 10 | Slide 2 | One minute, three sentences |
| Final approach and how we arrived at it | 20 | Slides 3, 4 and 5 | Explain the formula in words. Say what each round exposed |
| Explain every chart, give takeaways | part of the 20 | Slides 6, 8, 9 and 10 | Say what the axes and bars are before the takeaway |
| What did not get done and why | 10 | Slide 11 | Say it plainly. Five rows, each with a reason |
| Demonstration with inputs and outputs | 10 | Slide 6 | One real turn. Name the input, the scores and the output |
| Answer technical questions | 10 | The questions section below | Each of us owns an area. Pass a question by name |

Also asked: submit the deck file by the morning of our slot, one per group. If we change the deck after presenting, mark the changes in color.

## Run of show

| # | Slide | Who | Time | The sentence that must land |
| --- | --- | --- | --- | --- |
| 1 | Title | Andre | 0:20 | Does seeing someone again bring back the right memory? |
| 2 | The goal | Andre | 1:00 | People are reminded by who they see. Agents are not. Our answer so far is no, and we know why |
| 3 | How the memory decides | Andre | 1:15 | A memory keeps the larger of a direct score and a link score, and only three are shown |
| 4 | The system | Ben | 1:00 | World, memory, replay, grading page. Replay makes comparing formulas free |
| 5 | How we got here | Ben | 1:15 | Each round fixed what the one before exposed |
| 6 | One real turn | Andre | 1:30 | The link lifted the old memory from 0.32 to 0.69 and it still missed the third slot by 0.01 |
| 7 | The blind question | Ryan | 1:00 | One memory came through a link, the other is what it pushed out, and the grader cannot tell which |
| 8 | The result | Ryan | 1:15 | The linked memory lost 2 to 7, and graders agreed on 9 of 23 |
| 9 | Why: the worlds | Ben | 1:15 | The beings who come back are strangers. 27 of 30 worlds have no return with a past |
| 10 | Why: the memory | Andre | 1:00 | Three slots fill in 10 turns. Forgetting takes 40 |
| 11 | Not done, and why | Ryan | 1:15 | The instrument works. The test it was built for has not happened yet |
| 12 | What we can claim | Andre | 0:45 | A negative result with a diagnosis and a design for the next test |
| 13 | Questions | All | | |

Backups after slide 13: the ten formulas, replay numbers, cost and scale.

Handoffs: say the next person's name. "Ben will show the system around it." It counts as taking part and it saves time.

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

| Number | What it is | Command |
| --- | --- | --- |
| 2 against 7 | Scenes won by the linked memory against the recent one, of 25 | `make results` |
| 13 split, 2 same, 1 not graded | The other 16 scenes | `make results` |
| 9 and 9 | Andre's picks, linked and recent | `make results` |
| 5 and 14 | Ryan's picks, linked and recent | `make results` |
| 9 of 23 | Scenes where Andre and Ryan gave the same answer. Chance alone gives about 8 | `make results` |
| 5 of 14 | Ryan's picks for the recent memory where the reason given was "more recent" | `pairs_ryan.csv` |
| 115 to 30 | Cards before and after the fairness rules | [TIMELINE.md](TIMELINE.md) step 9 |
| 27 of 30 | Worlds with no return with a past | `make report RUNS="..."` |
| 0, 0, 2, 4, 0 | Returns with a past in the five worlds on slide 9 | `make report` |
| 45, 8, 3 | In 100 memories, how many are shown at age 1, 6 to 10 and 21 to 30 turns | `make ages` |
| 82, 55, 13 | In 100, how many are still above the cutoff at 21 to 30, 31 to 40 and 41 to 60 turns | `make ages` |
| 0.32, 0.69, 0.70 | Slide 6: the old memory without its link, with it, and the third slot | `/world`, `returning_2`, Child_AdaEsme2, turn 64 |
| 52 of 97 | Reunions where `returning` brought the old memory back on replay. No links 14, chained 13, ACT-R 31 | [TIMELINE.md](TIMELINE.md) step 7 |
| 30, 10, 330, $2 | Worlds, formulas, cards, cost of one 300-turn world | [WORLD_LOG.md](WORLD_LOG.md) |

## Slide 6 in detail

Everyone should be able to walk this slide, because it is the demonstration and it explains the result.

- **Input.** World `returning_2`, turn 64, the `returning` formula. Child_AdaEsme2 sees Child_FinnEsme2 for the first time in 30 turns. It gave them energy on turns 27, 29 and 30. It holds 41 memories.
- **Recent memories (rows 1 to 4).** Similarity about 0.6 and almost no fade, so the direct score is about 0.6. The link adds 0.05.
- **The old memory (row 5).** 30 turns old. Similarity 0.63 times fade 0.36 gives a direct score of 0.23. The link gives 0.58. That is the pull of someone gone 30 turns (0.78) times a 30-turn-old link (0.74), with no crowd penalty because it is the newest memory of that person.
- **Score.** The larger of the two goes through the paper's recall formula, which keeps the order. So 0.58 becomes 0.69. Without the link the memory scores 0.32.
- **Output.** Slots go to 0.75, 0.74 and 0.70. The old memory at 0.69 is fifth. The being stays put and thanks Child_FinnEsme2.
- **Why row 30 is low.** The gift itself is another memory of the same person. Only one memory per person skips the crowd penalty, so the gift got a link score of 0.23.
- **To show it live.** Run `make grade`, open http://127.0.0.1:5057/world, pick `returning_2`, click the line "Child_AdaEsme2 sees Child_FinnEsme2 again after 30 turns". It needs the world on your machine: `make worlds RUNS=returning_2`. The slide is the plan. The live page is only if there is time.

## Questions they may ask

The owner answers first. Anyone can add.

### The memory (Andre)

**How is similarity computed?** Cosine similarity between text embeddings of the memory and of what the being sees and hears now. The embedding model is all-MiniLM-L6-v2, run locally.

**What exactly is the fade?** e to the minus (turns since last recall, over 25 times the memory's strength). Strength starts at 1 and grows each time the memory is recalled. This is the formula from Hou et al. Our numbers match theirs equation by equation.

**How is our setup different from that paper?** They recall one memory when its probability passes 0.86. We show the top 3 above 0.15, because a being in a world needs more than one. We add links, which the paper does not have.

**How is a link made and how does it fade?** When a memory is stored it is tied to each person, place and thing the sim tagged on that turn. A link passes e to the minus (age over 100). A link that wins a slot gets stronger.

**What is the crowd penalty?** A person tied to more than 3 memories gets each route divided by 1 plus the log of (count over 3). It follows the fan effect in ACT-R.

**Why take the larger score and not add them?** Adding makes recent memories win twice, since a recent memory is both similar and freshly linked. We tried adding (`noisy_or`) and counting every route (`all_routes`). They are among the ten formulas.

**What does `returning` change?** The pull from a person is 1 minus e to the minus (turns away over 20). Someone here last turn pulls almost nothing. Someone back after 20 turns pulls at about two thirds. One memory per person skips the crowd penalty.

**Did you tune on the test data?** We picked `returning`'s settings on one world and scored once on 8 worlds it had never seen. It was our second pick of settings. The first scored 19 of 97, the second 52. We say so on the backup slide.

**Why three slots? Would more slots fix it?** Three keeps the prompt short. We have not run worlds with more. Replay can test it for free and it is the first thing we would try. More slots would let the old memory in, and then the question becomes whether the model uses it.

**How does ACT-R compare?** We wrote the ACT-R equation as odds so it fits the same frame. On replay it brought the old memory back at 31 of 97 reunions. In the village world it did best (63 of 88), but it also brings back two-turn-old memories. Graded scenes from ACT-R went 2 linked, 2 recent, 9 split.

### The worlds (Ben)

**What is the simulation?** TerraLingua, an existing open simulation of LLM beings on a grid. We did not write it. We run a later release where a being is told who gave to it or stole from it. Our memory replaces its memory.

**Which model, and why?** gpt-5-mini with low reasoning. A 300-turn world costs about $2. A bigger model was out of budget for 30 worlds.

**How does the sim call the model?** Through a proxy, so the sim does not change when the model does.

**Why did the village worlds fail?** Beings told to walk between villages said they would monitor the food, and starved. When the world moved them on a calendar we got 88 returns and 1 gift. With nothing at stake a return means nothing.

**Why do beings with a past never part?** They deal with family. A being gives to its children and its children's other parent, and they move together. Whoever wanders off and comes back never dealt with you.

**One world has 26 returns with a past. Why not use it?** `world_hou_fixes` is an older-engine world with a busy score of 1.9. Two pairs traded gifts in the first turns and then met every 22 to 25 turns. It is too quiet to grade.

**Is replay really the same as running live?** It reproduces which three memories were picked on every recorded turn. Ben's memory store, which runs apart from the sim, matched 5,217 of 5,217 turns. What replay cannot show is what the being would have done with different memories.

### The grading (Ryan)

**Why human graders and not an LLM judge?** Believability is a human judgment. We built a judge model for single cards and we do not report it for pairs.

**How do you know the test is blind?** No ages, no scores, no formula names on the card. Which memory is A or B is set per grader. The page saves a hash of the card text with each answer.

**How much do graders agree?** Andre and Ryan gave the same answer on 9 of 23 scenes. Chance gives about 8. Cohen's kappa is 0.09. That is close to no agreement, and it is a finding. "Which memory helps" is not something people share a standard for yet.

**Is 2 against 7 significant?** No. On the 9 scenes with a winner a sign test gives p of about 0.18. We say there is no support for the claim. We do not say links hurt.

**Why only 25 scenes?** The fairness rules cut 115 cards to 30. A card is dropped when the world is quiet, when it is in the first 30 turns, or when the linked memory is already in the story on the card. In 32 of 58 scenes the link only brought back one of the last four turns.

**Why are 13 scenes split?** Most scenes have two votes so far, and two votes that differ make no majority. Ben has 18 cards left.

**What would a better measure be?** What the being does. At a return with a past, does it give back, or keep away from someone who stole from it? That needs worlds with such returns.

### The result (anyone)

**So did the project fail?** The claim was not supported. The system works, and we can say why the test was not fair: three slots, and strangers. A negative result with a measured cause is a result.

**What is the one thing you would do next?** Stage a deal between two beings, part them for more than 20 turns, bring them back. Pick the world by busy and returns with a past, set before the run.

**What would you do differently?** Check sooner that the worlds produce the situation the claim is about. We built the memory in September and only counted returns with a past in December.

**What did each of you do?** Andre: the memory, formulas, replay, the worlds' rules, the pages. Ben: the proxy, the newer engine, the memory store and databases. Ryan: the evaluation protocol, the log and scoring tools, the behavior pilot. All three graded.

## Before the day

- [ ] Andre exports the deck (Share, then Export, PowerPoint or PDF) and submits it by the morning of our slot.
- [ ] Ben finishes his 18 cards if he can. Then rerun `make results` and update slides 8 and 11.
- [ ] Two timed run-throughs. Aim for 12:30.
- [ ] Each of us reads our questions section out loud once.
- [ ] If we show the live page, `make worlds RUNS=returning_2` on the laptop that presents.
- [ ] If anything changes after we present, mark it in color before resubmitting.
