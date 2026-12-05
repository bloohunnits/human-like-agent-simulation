# Study guide: questions and answers about our project

Written 2026-12-05 for the final talk on December 10. Read it top to bottom once, then have someone ask you the questions out loud. The deck is at https://claude.ai/artifact/QhCtmJsYRFK5vzFQMjfM4Y. The run of show and the rubric map are in [TALK_PREP.md](TALK_PREP.md). Every number here can be printed again with the command in the table in that file.

Each section has an owner who answers first in the room. Everyone should be able to answer the first two sections.

## The project in one minute

People are reminded of things by who they see. An LLM agent is not: its memory picks what is recent and similar to the moment. We built a memory where seeing a person pulls back a memory linked to that person, even an old one. Our claim was that this linked memory helps the agent more than the recent memory it pushes out.

To test it we needed a world where agents build a history, part and meet again. We used an open simulation called TerraLingua and spent most of the project tuning it. We then showed people pairs of memories, blind, and asked which one helps more.

So far the claim is not supported: the linked memory won 2 scenes and lost 7. We can show two reasons. Only three memories fit in the prompt, so an old memory has to beat three fresh ones. And our worlds almost never produce a reunion between two beings with a history.

## Words we use

| Word | What it means |
| --- | --- |
| Being | One agent in the world. It is a language model called once per turn |
| Turn | One step of the world. Every being acts once |
| Memory | One past turn of one being, saved as a few sentences of text |
| Link | A tie between a memory and a person who was nearby when it was made |
| Slot | One of the three places in the prompt for a memory |
| Cutoff | 0.15. A memory under it is never shown |
| Formula | One way of scoring memories. We built ten |
| Replay | Running a formula on a recorded world, with no model and no cost |
| Busy | Turns in 100 that are a gift, a theft, a note or a child request. 5 or more is busy enough to grade |
| Return | A being sees someone again after more than 20 turns apart |
| Return with a past | A return where one of the two gave to, took from or asked the other for a child before they parted |
| Pair card | One scene and two memories, shown blind to a grader |

## 1. The basics (everyone)

**What is the project in one sentence?** We built a memory for LLM agents where seeing someone can bring back an old memory of them, and tested whether people find that memory more helpful than a recent one.

**What is the claim?** A memory brought back by a link to a person helps the agent more than the recent memory it replaces.

**What goes into the memory?** Two things. The scene: who the being can see right now and what was just said. And the being's stored memories, one for each turn it has lived, each tagged with who was nearby.

**What comes out of the memory?** Three memories, as plain text. They are written into the being's prompt under the heading "What comes to mind".

**What does one memory look like?** A real one, from Iris in world `returning_1`: `Chose action move: {"direction": "up"}. Nearby: Dov, Hana. Heard Hana said "Heading north to the nearby food at (0,1)."`, then what Dov said, then what Iris said. It is the whole turn: the action, who was near, what was heard and what was said.

**What goes into the model?** One prompt per being per turn. It holds the last turn, the scene now, the being's energy and how many turns of life it has left, a short note the being wrote to itself, our three memories, anything it witnessed, and the list of actions it may take.

**What comes out of the model?** One reply in a fixed format: an action, a message everyone nearby hears, and a new note to itself (150 tokens at most).

**What actions can a being take?** Move one square or stay, give energy to someone in view, take energy from someone in view, leave a note on the ground, or ask another being for a child.

**Where does the language model come in?** Only as the being. The memory itself uses no language model. It is arithmetic on text embeddings, which is why a recorded world can be replayed for free.

**Which model?** `gpt-5-mini` on low reasoning effort for every world we graded. Early worlds used `gpt-5-nano`. A 300-turn world costs about $2.

**What is TerraLingua?** An open simulation from Cognizant AI Lab (2026). LLM beings live on a grid, eat food for energy, have children, die, and can leave written notes that outlive them. It sets no goals, no roles and no relationships. Anything social has to emerge.

**What did you build and what did you reuse?** We reused the simulation. We built the memory and its ten formulas, the changes to the world's rules, the proxy that lets the simulation call any model, the replay, the grading page and the tools that measure a world.

**What is the paper you build on?** Hou, Tamoto and Miyashita, CHI 2024. It gives an agent a memory that fades with time and fades slower each time it is recalled. It has no links between memories. We also wrote ACT-R (Honda et al., HAI 2025) as one of our formulas.

## 2. The demonstration, slide 5 (everyone)

**Walk me through the example.** World `returning_1`, turn 41. Iris sees Dov, Cleo and Ada. Dov has just said he is taking 1 energy from Jonas to avoid dying. Iris holds 41 memories and has not seen Dov for 39 turns.

**What did the memory do?** With no links the top three would be her memories of turns 40, 39 and 26, all recent. Her memories of turns 2 and 1, the last time she was near Dov, had faded to 0.18. Seeing Dov lifted them to 0.70 and 0.69. They took the second and third slots and pushed out turns 39 and 26.

**What came out?** The prompt held turns 40, 2 and 1. Iris moved north and said "Moving north toward the food at (0,1)."

**Where do 0.18 and 0.70 come from?** The memory of turn 2 is 0.46 alike and has faded to 0.26 of full strength, so its direct score is 0.12, which the paper's recall formula turns into 0.18. The pull from Dov is 0.86 because he was away 39 turns. The link passes 0.68 at that age. 0.86 times 0.68 is 0.58, which the recall formula turns into 0.70.

**What is the takeaway?** The link did what we built it to do. But the memory it brought back was a hello from the first turns of the world. Iris and Dov had never dealt with each other, so there was nothing better to recall.

**Can you show it live?** Run `make grade`, open http://127.0.0.1:5057/world, pick `returning_1` and click the line "Iris sees Dov again after 39 turns. They have no past." It needs the world on your machine: `make worlds RUNS=returning_1`.

## 3. The memory (Andre)

**How is "alike" computed?** Cosine similarity between text embeddings of the memory and of what the being sees and hears now. The embedding model is all-MiniLM-L6-v2, run locally.

**What exactly is the fade?** e to the minus (turns since last recall, over 25 times the memory's strength). Strength starts at 1 and grows each time the memory is recalled. This is the formula from Hou et al. Our numbers match theirs equation by equation.

**How is our setup different from that paper?** They recall one memory when its probability passes 0.86. We show the top 3 above 0.15, because a being in a world needs more than one. We add links, which the paper does not have.

**How is a link made?** When a memory is stored it is tied to each person, place and thing the simulation tagged on that turn. The names come from the simulation's own tags, never from matching words in text.

**How does a link fade?** A link passes e to the minus (age over 100).

**What is the crowd penalty?** A person tied to more than 3 memories gets each route divided by 1 plus the log of (count over 3). It follows the fan effect in ACT-R.

**Why take the larger score and not add them?** Adding makes recent memories win twice, since a recent memory is both similar and freshly linked. We tried adding (`noisy_or`) and counting every route (`all_routes`). They are among the ten formulas.

**What is the `returning` formula?** Our final one. The pull from a person is 1 minus e to the minus (turns away over 20). Someone here last turn pulls almost nothing. Someone back after 20 turns pulls at about two thirds. One memory per person skips the crowd penalty.

**Why did you need it?** With the first link formulas the newest memory of a person had the strongest link in 99 of 100 turns. Links brought back what the being had just seen.

**Did you tune on the test data?** We picked `returning`'s settings on one world and scored once on 8 worlds it had never seen. It was our second pick of settings. The first scored 19 of 97, the second 52. We say so on the backup slide.

**Does any formula do what you wanted?** On replay, yes. At 97 reunions `returning` brought the old memory back 52 times. No links 14, chained 13, ACT-R 31.

**Why three slots? Would more slots fix it?** Three keeps the prompt short. We have not run worlds with more. Replay can test it for free. More slots would let the old memory in, and then the question becomes whether the model uses it.

**What are the two clocks?** A memory stops being shown after about 10 turns, because newer ones take the three slots. It only fades under the cutoff after 40 to 60 turns. So an old memory is crowded out long before it is forgotten.

**How does ACT-R compare?** We wrote the ACT-R equation as odds so it fits the same frame. On replay it brought the old memory back at 31 of 97 reunions. In the village world it did best (63 of 88), but it also brings back two-turn-old memories. Graded scenes from ACT-R went 2 linked, 2 recent, 9 split.

**Is replay really the same as running live?** It reproduces which three memories were picked on every recorded turn. Ben's memory store, which runs apart from the simulation, matched 5,217 of 5,217 turns. What replay cannot show is what the being would have done with different memories.

## 4. Tuning the world (Ben)

**Why did you have to tune the simulation at all?** The claim needs three things from a world: two beings with a history, a long parting and a return. TerraLingua gives none of that by design. In our first long worlds 99 of 100 actions were a single step, a being saw anyone else on 18 of 100 turns, nobody spoke, and 14 of 15 deaths were from hunger.

**Is TerraLingua always that quiet?** No. In the paper's own logs beings speak on 87 of 100 turns. Ours were quiet because of the small model and our first settings.

**What did you change, and what did each change do?**

| Setting | From | To | What happened |
| --- | --- | --- | --- |
| Model | `gpt-5-nano` | `gpt-5-mini` | From silent steps to deals, claims on food and apologies. Mini still rarely gives |
| Map and sight | 50 by 50, sees 3 steps | 25 by 25, sees 6 steps | Someone in view went from 18 to 86 turns in 100. Gifts and thefts from 5 to 55 a world |
| Food | Plenty, it piled up past 1,000 | Worth 5 a piece, then 8 | At 5 the world starved (13 thefts, 1 gift). At 8: 26 gifts, 28 thefts, 30 child requests |
| Children | One parent pays 50 | Each parent pays 25 | Births went from 3 to 8 and 9 |
| Ages | Everyone the same age | Mixed ages | First deaths spread out. Worlds still shrink to 2 or 3 beings by turn 150 |
| Witnesses | A being knows only what happens to it | Beings in sight are told about gifts, thefts, births and deaths | 161 witnessed memories in a test world |
| Partings | Two food areas | Two villages on a calendar | Returns went from 4 to 88. Fed by the world, beings gave 1 gift in 180 turns |

**What is the final setup?** Busy worlds: 10 beings on a 30 by 30 map, sight of 6 steps, food worth 8, lives of 100 turns, at most 20 beings, each parent pays 25 for a child. Village worlds: 8 beings on a 48 by 48 map, 15 turns together and 40 apart.

**What is density and why does it matter?** Beings per square, together with how far they see. With 8 beings on 2,500 squares seeing 3 steps, they almost never meet. With 8 on 625 squares seeing 6 steps, someone is in view most of the time. No meetings means no dealings and no memories about people.

**Why does food matter so much?** Scarcity is what makes beings deal with each other. With plenty of food nobody gives or steals. With too little everyone dies. Food worth 8 was the balance.

**What emerged that you did not ask for?** Debt: a starving being steals 1 energy, apologizes and promises to repay, and its victim keeps asking. Property: beings claim food out loud ("I yield the nearby 8s to Ben"). Meetings: they agree on a map spot and walk to it. Family: a group stands guard while two beings have a child, and 95 of 201 gifts in the three busiest worlds went to a child.

**What do the rules tell the beings?** The actions and their costs. In the newer engine also who gave to them or stole from them, and that only children carry on after they die. Nobody told them to apologize, claim food or stand guard.

**What went wrong when you told beings what to do?** Every hint showed up as its own artifact. A hint to keep messages short gave 1,212 one-word messages out of 1,219. Told where food grows, beings stood beside it "monitoring" and 5 of 8 starved. So the village calendar moves beings itself.

**Why could you not get stakes and reunions in one world?** Hunger makes beings deal with each other, but the ones who deal are family and family stays together. A calendar makes them part and return, but with plenty of food they stop dealing, and with scarce food most died (13 alive at turn 40, 5 at turn 80).

**How many reunions with a past did you get?** 27 of 30 worlds have none. No busy world has more than 4. A fair test needs about 20.

**One world has 26. Why not use it?** `world_hou_fixes` is an older-engine world with a busy score of 1.9. Two pairs traded gifts in the first turns and then met every 22 to 25 turns around one food area. It is too quiet to grade.

**Why TerraLingua and not another simulation?** It is open, has many agents, births and deaths, and notes that outlive their writers. We chose it early and did not compare simulations first. A simulation that starts agents with relationships might have been a shorter road. Smallville, from the Generative Agents paper (Park et al., 2023), starts agents with identities, relationships and daily routines. Concordia, from Google DeepMind, lets the designer give agents backstories and goals. We have not tried either.

**Why not a bigger model?** Cost and time. Every world ran on `gpt-5-mini` or smaller. It is the first thing on our list for the final paper.

**How does the simulation call the model?** Through a proxy Ben built, so the simulation does not change when the model does.

**Can you repeat a world?** No. The engine takes a seed and does not use it, and the model varies. The same settings gave a world with 3 gifts and a world with 104.

## 5. The evaluation (Ryan)

**How did the evaluation work?** We built a grading page. It shows one scene from a recorded world and two memories. One is the memory a link brought into the top three. The other is the recent memory it pushed out. The grader answers one question: which memory helps this being more right now? The answers are A, B, both about the same, or neither.

**What is on a card?** Who the being is and the turn, a small map of what it can see, the last few turns written as a script, the moment right now with its energy and who is near, then Memory A and Memory B.

**How do you know it is blind?** No ages, no scores and no formula names on the card. Which memory is A or B is shuffled for each grader. An answer is stored by memory, never by letter.

**Why pairs?** Our first cards asked whether one memory belongs. Almost everything looked fine alone. A pair forces a choice between the link and what it cost.

**Which cards did you grade?** Only from busy worlds, only after turn 30, and only when the linked memory is not already in the script on the card. That took 115 cards to 30. In 32 of 58 scenes the link had only brought back one of the last four turns, which tests a longer recent window and nothing about links.

**Who graded?** The three of us. Andre and Ryan graded all 23 of their cards. Ben has graded 5.

**What was the result?** Of 25 scenes the recent memory won 7, the linked memory won 2, 2 were the same, 13 had no majority and 1 is not graded yet. Andre picked linked 9 times and recent 9 times. Ryan picked linked 5 and recent 14.

**Is 2 against 7 significant?** No. On the 9 scenes with a winner a sign test gives p of about 0.18. We say there is no support for the claim. We do not say links hurt.

**How much do graders agree?** Andre and Ryan gave the same answer on 9 of 23 scenes. Chance gives about 8. Cohen's kappa is 0.09. That is close to no agreement, and it is a finding. "Which memory helps" is not something people share a standard for yet.

**Why do graders disagree?** The two memories on a card often read alike. They share 42 in 100 words, because a memory is a whole turn and turns near each other look the same. On the card in the deck the three of us gave three different answers.

**Can graders tell which memory is recent?** Often. The cards hide ages, yet in 5 of Ryan's 14 picks for the recent memory the written reason was that it looked more recent.

**Why human graders and not an LLM judge?** We tried one. Two models agreed with each other at kappa 0.15 on 31 cards, so we used people.

**Why are 13 scenes split?** Most scenes have two votes so far, and two votes that differ make no majority.

**What would a better measure be?** What the being does. At a return with a past, does it give back, or keep away from someone who stole from it? That needs worlds with such returns. Ryan built an offline pilot for it and tested it on invented examples.

## 6. The result and what is next (anyone)

**So did the project fail?** The claim was not supported. The memory and the grading work, and we can say why the test was not fair: three slots, and beings with no history. A negative result with a measured cause is a result.

**Did you know the world would be the hard part?** We knew from the start that the claim needs history and reunions, and we tuned for it from October. What came late was one number that counts it. Returns with a past was first measured on December 3.

**What would you do differently?** Count returns with a past on the first world, before building more formulas. And compare simulations before choosing one.

**What is left before the final paper?**

1. Stage the history: a deal between two beings, then a parting of more than 20 turns, then a return. Designed, not run.
2. Longer lives and longer worlds, so two beings can build a past (`--agent_lifespan 300` has not been run).
3. A bigger model.
4. Another simulation that starts agents with relationships.
5. Finish the grades, then check what a being does after it remembers.

**How will you know a new world is worth grading?** Before anyone grades, `make report` prints busy and returns with a past. Those numbers never look at which formula won, so picking a world by them is fair.

**What did each of you do?** Andre: the memory, the formulas, replay, the worlds' rules, the grading and world pages. Ben: the proxy, the newer engine, the memory store and databases. Ryan: the evaluation protocol, the log and scoring tools, the behavior pilot. All three graded.

## Test yourself

Cover the answers and say each one out loud in two sentences.

1. What goes into the memory and what comes out?
2. What goes into the model and what comes out?
3. What are the two ways a memory can come to mind?
4. Why does a link have to push a memory out?
5. What are the three things the claim needs from a world?
6. Name three settings we changed and what each did.
7. Name two behaviors that emerged.
8. Why did we get stakes or reunions and never both?
9. What does a grader see on a card, and what is hidden?
10. What was the result, and is it significant?
11. What are the two reasons the linked memory lost?
12. What are the first two things we would try next?
