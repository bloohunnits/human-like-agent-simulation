# Plan for the final talk

Written 2026-12-03. The October roadmap put the talk in the week of 2026-12-07. If that still holds there are only days left, so this plan favors what we already have over new work. Two things are still needed from Andre: the rubric and the exact date and length. The rubric map at the bottom is blank until then.

## The idea in one breath

People are reminded of an old moment when they see the person it was about. LLM agents are not. Their memory picks what is recent and similar, so someone who comes back after a long time is a stranger again. We built a memory where seeing someone can pull back a linked memory, put it in a world of LLM beings, and built the tools to tell whether that makes them remember the right thing.

## What we can honestly claim

1. **A working engine.** Ten memory formulas, from no links to ACT-R, all runnable live and all replayable on a recorded world for free.
2. **A working instrument.** A blind grading page, a list built so nobody grades a card that cannot test the claim, and three graders.
3. **A measured answer so far: no.** On 25 scenes the linked memory won 2, the recent memory it replaced won 7, and graders split on 14.
4. **We know why.** The worlds almost never produce the situation the claim is about. A world has 6 to 94 returns, and at most 4 of them are between beings who ever dealt with each other. An old memory of a stranger has nothing to say.
5. **We know what the test has to be.** A world with returns between beings with a past, picked by numbers that do not look at the result.

That is a real result. It is a negative finding with a diagnosis and a design for the next test. Present it that way. Do not present it as a win.

## The semester as iterations

This is the "considerable progress" slide. Each row is something we believed, what we built to test it, and what it taught us. Dates are from the repo history.

| When | What we built | What it taught us |
| --- | --- | --- |
| Sep 17 to 27 | Research notes, the proposal, two forgetting curves (Hou and ACT-R), the first memory graph | The nearest prior work forgets by time alone. Nobody ages a link on its own clock inside a multi-agent world. |
| Late Sep | The associative engine, worked examples (the pinwheel) | In a built example a link keeps a memory reachable from turn 33 to 139 when similarity alone loses it. Only an example. |
| Oct | Ben's stand-in model server, so the sim can run without the real model. The October roadmap | We had an engine and no real run. The roadmap named the gap. |
| Nov 3 to 10 | Ben's proxy, so any model can drive the sim without patching it. First real worlds, the first grading page, cards shown as a short script | The first real runs showed where engine and sim did not fit: beings needed their last turn shown and links needed a second hop. People could not read raw logs, so cards became plain stories. |
| Nov 16 to 17 | Ben's newer engine in use, free replay of any formula, Ryan's evaluation protocol and scoring, Ben's memory databases | Replay made formula comparison free. The newer engine tells a being who gave to it or took from it, which the claim needs. |
| Nov 23 to 27 | ACT-R as a live formula, the `returning` formula, two worlds run with it | A formula is one small class and can be compared with the others for free. `returning` is strict: it changed what came to mind 6 times in 1,672 turns. |
| Nov 28 to Dec 1 | The villages world (part for 40 turns, meet again), the busy rule, the rule against cards the story already shows | A calendar makes returns (88 and 72 against 6 to 12). It also removes hunger, and a world with no hunger has no gifts. At those returns only ACT-R brings the old memory back, and it brings back two-turn-old ones too. 32 of 58 swaps only tested a longer recent window, so we cut them. |
| Dec 1 to 3 | Three graders' answers, the world page, returns with a past, memory by age | The grades are flat and graders disagree (9 of 23 the same). Returns with a past are 0 to 4 a world. The slots run out at 10 turns, long before forgetting at 40 to 60. |

By the numbers: 27 merged pull requests, about 100 commits, 30 recorded worlds, 330 cards, about 80 tests, three graders.

## What we learned that we did not expect

Lead with these. They are the insight the rubric asks for.

1. **The bottleneck is three slots, not forgetting.** A memory stays above the cutoff for 30 to 40 turns. It stops being shown after about 10, because newer memories take the slots. Links matter by winning a slot, not by saving a memory from being forgotten.
2. **Reunions with a past almost never happen on their own.** Beings who deal with each other are family and stay together. Whoever comes back is a stranger.
3. **You can stage the return, but you lose the reason to care.** The calendar world got 88 returns and a busy score of 0.1.
4. **Recency is easy to spot and people prefer it.** The cards hide ages, yet graders named recency as the reason for 5 of 14 picks.
5. **People do not agree on which memory helps.** Two graders gave the same answer on 9 of 23 scenes. Any believability claim needs agreement first.
6. **Small models forget their instructions.** Beings told how to eat "monitored" the food and starved. The world had to move them.
7. **Picking worlds fairly is its own design problem.** We pick by busy and returns with a past, set before the run, never by which formula won.

## Slides

About 10 slides. "Have" means the figure or number exists today.

| # | Slide | What it shows | Have? |
| --- | --- | --- | --- |
| 1 | The idea | Seeing someone again reminds a person. It does not remind an agent. One picture | Have (deck v12 opening) |
| 2 | The claim | A linked memory helps more than the recent one it replaces. How we would know | Have |
| 3 | The system | Engine, sim, replay, grading page, world page. One diagram, with who built what | Needs a new diagram |
| 4 | One real card | A pair card as the grader saw it | Have (screenshot of `/rescued`) |
| 5 | The semester | The iteration table above, as a timeline | Needs drawing |
| 6 | The result | 2 against 7, 14 split. Per grader and per formula | Have (`make results`) |
| 7 | Why: the world page | One world read in plain words. Returns 12, with a past 2 | Have (screenshot of `/world`) |
| 8 | Why: two clocks | Memory by age: slots gone at 10 turns, forgetting at 40 to 60 | Have (`make ages`), needs a chart |
| 9 | What a fair test needs | Busy 5 or more, 20 returns with a past, set before the run. The table of worlds against the bars | Have |
| 10 | Where it goes | The staged deal, long lives, a bigger model. Whatever ran by then | Depends on the next days |

Backups: the formulas, the villages design and its three failed tries, the grading list rules, cost per world.

## What can still be added before the talk

Ranked by how much it strengthens the story for the time it takes. Owners are a suggestion.

| Work | Why it helps | Cost | Who |
| --- | --- | --- | --- |
| Finish the 18 cards | Every scene gets three votes, the 14 splits resolve | Free, 30 minutes | Ben |
| Stage the deal before the parting | The one world that would test the claim. Even one with 20 returns with a past is the slide 10 result | About $1 to $2 a try | Ben |
| Long lives on the newer engine | The older worlds suggest it gives returns for free | About $1 to $1.50 a try | Ryan |
| The same world on a bigger model | Shows whether weak beings are the limit | Check the price first | Ryan |
| Replay every formula at the returns with a past | A formula result that needs no graders: does the old deal come back? | Free | Andre |
| What beings do after a return with a past | The behavior result: give back, or keep away | Free once a world has them | Andre |
| Slides 3, 5 and 8 | The three figures that do not exist yet | Free | Andre |

Porting to a different sim is not on this list. It would take the days we have and bring back the problems the newer engine already solved.

## Rubric map

Paste the rubric and fill this in. One row per rubric line, the slide that answers it, and the evidence.

| Rubric line | Slide | Evidence |
| --- | --- | --- |
| | | |
