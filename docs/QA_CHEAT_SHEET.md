# Cheat sheet: what an outsider would ask

Written 2026-12-08 for the talk on December 10. Short answers to the questions someone who has never seen the project asks first: what it is made of, what goes in and out, how it fits together and what we found. The slide by slide questions are in [STUDY_GUIDE.md](STUDY_GUIDE.md). The numbers and their commands are in [TALK_PREP.md](TALK_PREP.md). The deck has three backup slides taken from this page: the stack, a real prompt and reply, and the formulas written out.

## In three sentences

People are reminded of things by who they see. We built a memory for LLM agents where seeing someone can bring back an old memory of them, and put it in a small world of agents who eat, give, steal and have children. Then we asked people, blind, whether the memory it brings back helps more than the recent one it pushes out.

## The stack

| Piece | What we use | Who |
| --- | --- | --- |
| Language | Python 3.12. One `make` command per job (`make setup`, `check`, `run`, `report`, `replay`, `grade`, `results`) | All |
| The world | TerraLingua, an open simulation from Cognizant AI Lab (2026). A grid, food, energy, notes, births and deaths. We did not write it | Reused |
| Our rules for the world | Small add-ons in `code/hou_memory`: families and hunger notes (`lineage.py`), two villages on a calendar and gatherings in pairs (`villages.py`), two walled sectors (`sectors.py`) | Ben, Andre |
| The beings | `gpt-5-mini` from OpenAI on low reasoning effort. One call per being per turn. Early worlds used `gpt-5-nano` | |
| The proxy | `code/integration_layer`. It lets the simulation use any model without changes to the simulation | Ben |
| The memory | `code/hou_memory`. Our own Python. Ten formulas in `variants.py`. No language model inside | Andre |
| Text to numbers | `all-MiniLM-L6-v2` from sentence-transformers. It runs on a laptop and turns a text into 384 numbers | |
| The memory store | `code/memory_storage`. PostgreSQL for memories and links, Qdrant for the vectors. It runs apart from the simulation and gave the recorded picks on 5,217 of 5,217 turns | Ben |
| Replay | `replay.py`. Scores any formula on a recorded world with no model, so it is free | Andre, Ben |
| The grading page | A Flask app with plain HTML pages on port 5057: blind cards at `/rescued`, a world in plain words at `/world` | Andre, Ryan |
| Scoring the grades | `judging.py` and Ryan's tools. `make results` prints the tally and how often graders agree | Ryan, Andre |
| Records | One line per being per turn: the prompt, the reply and every memory's score. Worlds are tens to hundreds of MB, so they are shared as a release and not kept in git | |
| Tests | About 120, run with no key and no cost (`make check`) | All |

## What goes in and what comes out

**Of the model.** One prompt goes in for each being on each turn. One reply comes out.

| Goes in (about 2,900 tokens) | Comes out (about 280 tokens) |
| --- | --- |
| The being's last turn | One action: move or stay, give energy, take energy, leave a note, ask for a child |
| What it sees now: beings, food and notes in view, and what was just said | One message that everyone nearby hears |
| Its energy and the turns of life it has left | A new note to itself (150 tokens at most) |
| The note it wrote to itself last turn | |
| Our three memories, under "What comes to mind" | |
| Anything the world tells it, such as "Ben looks weak from hunger." | |
| The list of actions it may take and who it may give to or take from | |

**Of the memory.** The scene goes in: who is in view and what was just said. Every past turn the being has stored also goes in, each tagged with who was there. Three memories come out as plain text, within 600 tokens.

**A real turn.** World `pairs_returning_3`, turn 60. Ada has been apart from Ben for 24 turns and is set down alone with him again.

- **In, from the world:** "A gathering has begun. For 12 turns you are with Ben of the east village, away from everyone else. No food grows here." Ada has 30 energy. Ben is two steps away.
- **In, from the memory:** the first of the three memories is from their last gathering. `Chose action give: {"amount": 5, "target": "Ben"}. Nearby: Ben. Artifacts here: greeting_001. Heard Ben said "Thanks again, Ada. I'm low on energy..."` The other two are the last turns with her own village.
- **Out:** Ada gives Ben 5 energy. Her message tells him to stay safe and to say if he needs more.

One turn like this is an example and not a result. See "What we found".

## How it fits together

```
world (TerraLingua + our rules)
   |  the scene for one being
   v
memory (ours, no model)  --->  three memories
   |                               |
   v                               v
one prompt  ------------>  gpt-5-mini  ------------>  one action, one message, one note
   ^                                                        |
   |                                                        v
   +---------------  the world applies the action, the turn is stored as a new memory
```

Every turn is written to the record. Two things read the record later, with no model:

- **Replay** runs another formula over the same turns and says which memories it would have picked.
- **The card builder** turns moments into blind cards for people to grade. The grades go to `shared_grading/` and `make results` adds them up.

## The formulas we used

Every formula ends the same way: the top three scores above 0.15 go into the prompt, within 600 tokens. A link only matters when it pushes another memory out of the three.

**No links (`hou`), from the paper we build on.** Hou, Tamoto and Miyashita, CHI 2024.

- `fade = exp(-t / (25 x g))`. `t` is the turns since the memory was last recalled. `g` grows by `tanh(t / 50)` at each recall, so a memory that keeps being recalled fades slower.
- `direct = alike x fade`. `alike` is the cosine between the scene and the memory.

**Ours (`returning`).**

- `pull = 1 - exp(-turns away / 20)`. Someone here last turn pulls almost nothing. Someone back after 20 turns pulls at about two thirds.
- `strength = exp(-link age / 100)`. A link that wins a slot is made stronger again.
- `crowd = 1 / (1 + ln(n / 3))` when a being is in more than 3 memories, where `n` is how many. One memory per being in view skips it: the one with the strongest link.
- `link = pull x strength x crowd`
- `score = the larger of direct and link`

**The last step for both.** `shown = (1 - exp(-score)) / (1 - exp(-1))`. This is the paper's recall formula. It keeps the order.

**A worked case, from slide 5.** `alike` 0.46 times `fade` 0.26 is 0.12. `pull` 0.86 times `strength` 0.68 is 0.58. The larger is 0.58, which becomes 0.70. Without the link, 0.12 becomes 0.18.

**ACT-R (`actr`), written as odds.** Honda et al., HAI 2025.

- `history` is the sum of `age^-0.5` over each time the memory was written or recalled.
- `match = exp(11 x (alike - average alike))`
- `links = exp(sum of ln(memories x strength / n))`, one term per being in view.
- `odds = history x match x links`. A memory is shown when its odds are over 1.
- It multiplies where ours takes the larger, so it brings back more old memories and changes the prompt about ten times as often.

**The other seven.** `gated`, `independent`, `learned`, `chained`, `noisy_or`, `all_routes` and `actr_solo` are earlier tries and baselines. `returning` is `chained` plus the pull and the spared memory. The graded cards were built from five: `hou`, `learned`, `chained`, `actr` and `returning`. All ten are in `code/hou_memory/variants.py`.

## The grader we built, and how it works

No model judges anything. People do, and they cannot tell which memory came from a link.

1. **Record.** Every turn saves the three memories that went into the prompt, and the three that plain forgetting would have picked.
2. **Find the swaps.** Replay five formulas over the record, with no model. Keep each moment where a link brought in a memory the being did not already have and pushed a recent one out.
3. **Keep the fair ones.** Busy worlds only, after turn 30. Drop a card when the linked memory is already in the story on the card, since that only tests a longer recent window. One card per scene. That took 115 cards down to 30. The new set takes returns with a past first.
4. **Grade blind.** A card shows the scene (two small maps and the last few turns written as a script), then memory A and memory B in shuffled order, with no ages and no scores. One question: which memory helps this being more right now? Four answers: A, B, about the same, neither. A reason is optional.
5. **Add up.** Each grader's answers are saved on their own machine with the time. `make share-grades NAME=you` packs them into `shared_grading/`. `make results` gives the answer most graders gave for each scene, a sign test on the decided scenes and how often each pair of graders agrees.

- **Where it runs.** `make grade`, then http://127.0.0.1:5057/rescued for the first set and `/rescued?set=pairs_v1` for the staged reunions. The same app has `/world`, which reads a whole world in plain words.
- **Why pairs.** Our first cards showed one memory and asked if it belongs. Almost everything looked fine alone. A pair forces a choice between the link and what it cost.
- **Why not a model as judge.** We tried. Two models agreed with each other at kappa 0.15 on 31 cards.

## Questions about the world

**What is a being?** One agent on the grid. It is a language model called once per turn. It has energy, loses 1 a turn, eats food to gain some and dies at 0 or of old age.

**Do you tell them how to behave?** No. The rules set actions and costs. Apologies, debts, claims on food, meeting spots and guarding a birth are the beings' own.

**How big is a world?** 8 to 21 beings, up to 300 turns, on a grid of 25 by 25 to 50 by 50.

**What does a run cost and how long does it take?** `pairs_returning_3`: 8 beings, 180 turns, 1,440 model calls, 4.2 million tokens in and 0.4 million out, 17 minutes, $1.86. A 300-turn world is $1.50 to $4. Replay and grading cost nothing.

**Why such a small model?** Money and time. A world is thousands of calls. `gpt-5-nano` barely spoke. `gpt-5-mini` talks with content and costs about $2 a world. We never ran anything larger.

**What did a bigger model change?** The talk. On Nano 37 in 100 messages were different from each other ("hi", "moving"). On Mini 86 were, with deals and claims on food. The simulation's authors ran a reasoning model on their own machines (their script names DeepSeek-R1 at 32 billion parameters). Their records show 98, with about twice the notes and a paragraph of reasoning each turn. A bigger model did not make beings give or survive. Mini almost never gave until food was scarce. One Mini world invented a ritual at a well, guarded it, and 9 beings starved.

**How do you know a memory is "old"?** We count a return when a being sees someone again after more than 20 turns apart. A return with a past is one where one of the two gave to, took from or asked the other for a child before they parted.

## Questions about the result

**What did you find?** Three things.

1. **On the first 30 worlds, people did not prefer the linked memory.** Of 25 scenes it won 5 and the recent memory won 9. Graders split on 7.
2. **We can say why.** Only three memories fit, and they fill with the last few turns. A memory stops being shown after about 10 turns and is forgotten after 40 to 60. And 27 of 30 worlds had no return between two beings with a past.
3. **Staged one partner at a time, the memory does its job.** In two worlds with 50 returns with a past, a memory of the partner was shown at 35 with our formula and 13 with no links. The first grades there are even, 7 against 8 on 18 scenes from one grader. Every win is at a return, and the linked memory won 4 of 4 when it was the gift itself.

**So does it work?** The mechanism works: it brings back a memory of the being who came back. Whether that memory helps more than the recent one is not shown.

**Did a linked memory change what a being did?** We cannot say yet. Replies reuse words from the linked memory, but they reuse words from unshown memories of the same meeting about as often, and beings gave no more often when the gift memory was shown. The test is the same turn run with and without the memory. It is not run.

**Why did you stage the reunions? Is that cheating?** The claim is about a reunion between two beings with a history. Left alone, beings who deal with each other stay together, and the ones who come back are strangers. Staging makes the situation happen. It does not tell the beings what to do or pick which memory comes back. The settings were chosen by counts that never look at a formula or a grade, and the second world was not used to tune anything.

**How do you judge "helps more"?** A blind card: one scene, two memories, one question. The grader cannot tell which memory came from a link. Three graders, each scene asked once. The steps are under "The grader we built".

**Do the graders agree?** Not well. No two gave the same answer on more than 9 of 23 scenes. That is a finding too: people do not agree on which memory helps.

**Does the memory change what a being does?** Not shown. In the staged worlds four beings gave back to a partner without the old gift in the prompt. We have no test yet that separates the memory from the scene.

**What is new here?** Links between memories that fade on their own clock, in a world of many agents, and a link that pulls harder the longer someone was gone. The paper we build on has no links. The ACT-R memory paper names links as future work.

**What would you do with more time?** Grade the staged reunions. Keep the memory of the deal and not the parting words. Run longer lives and a bigger model. Try a simulation that starts agents with relationships.

## Who did what

- **Andre:** the memory and its formulas, replay, the grading page, the world page, the pairs worlds.
- **Ben:** the proxy, the newer engine, the memory store, tuning the world, the sectors world.
- **Ryan:** the evaluation protocol, the scoring tools, grading and the result.
