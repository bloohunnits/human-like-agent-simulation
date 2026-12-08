# Cheat sheet: what an outsider would ask

Written 2026-12-08 for the talk on December 10. Short answers to the questions someone who has never seen the project asks first: what it is made of, what goes in and out, how it fits together and what we found. The slide by slide questions are in [STUDY_GUIDE.md](STUDY_GUIDE.md). The numbers and their commands are in [TALK_PREP.md](TALK_PREP.md). The deck has two backup slides taken from this page: the stack, and a real prompt and reply.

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

## How the memory picks three

1. **Direct score.** How alike the memory is to the scene, times how much it has faded. Fade is from Hou, Tamoto and Miyashita (CHI 2024): it drops with time and each recall slows it.
2. **Link score.** Each memory is tied to the beings, places and things that were there. Seeing one of them pulls on its memories. The pull is weaker for an old link and for a being tied to many memories.
3. **The larger of the two wins.** The top three above 0.15 go into the prompt.
4. **Our formula, `returning`.** The pull grows with how long the being was out of view, and one memory per being in view is spared the crowd penalty.

A link only matters when it pushes another memory out of the three.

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
3. **Staged one partner at a time, the memory does its job.** In two worlds with 50 returns with a past, a memory of the partner was shown at 35 with our formula and 13 with no links. Those cards are not graded yet.

**So does it work?** The mechanism works: it brings back a memory of the being who came back. Whether that memory helps more than the recent one is not shown.

**Why did you stage the reunions? Is that cheating?** The claim is about a reunion between two beings with a history. Left alone, beings who deal with each other stay together, and the ones who come back are strangers. Staging makes the situation happen. It does not tell the beings what to do or pick which memory comes back. The settings were chosen by counts that never look at a formula or a grade, and the second world was not used to tune anything.

**How do you judge "helps more"?** A blind card: one scene, two memories, one question. The grader cannot tell which memory came from a link. Three graders, each scene asked once.

**Do the graders agree?** Not well. No two gave the same answer on more than 9 of 23 scenes. That is a finding too: people do not agree on which memory helps.

**Does the memory change what a being does?** Not shown. In the staged worlds four beings gave back to a partner without the old gift in the prompt. We have no test yet that separates the memory from the scene.

**What is new here?** Links between memories that fade on their own clock, in a world of many agents, and a link that pulls harder the longer someone was gone. The paper we build on has no links. The ACT-R memory paper names links as future work.

**What would you do with more time?** Grade the staged reunions. Keep the memory of the deal and not the parting words. Run longer lives and a bigger model. Try a simulation that starts agents with relationships.

## Who did what

- **Andre:** the memory and its formulas, replay, the grading page, the world page, the pairs worlds.
- **Ben:** the proxy, the newer engine, the memory store, tuning the world, the sectors world.
- **Ryan:** the evaluation protocol, the scoring tools, grading and the result.
