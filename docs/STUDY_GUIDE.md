# Study guide: questions and answers about our project

Written 2026-12-05 for the final talk on December 10. Read it top to bottom once, then have someone ask you the questions out loud. The deck is at https://claude.ai/artifact/QhCtmJsYRFK5vzFQMjfM4Y. The run of show and the rubric map are in [TALK_PREP.md](TALK_PREP.md). Every number here can be printed again with the command in the table in that file. The short answers for someone who has never seen the project are in [QA_CHEAT_SHEET.md](QA_CHEAT_SHEET.md).

Each section has an owner who answers first in the room. Everyone should be able to answer the first two sections.

## The project in one minute

People are reminded of things by who they see. An LLM agent is not: its memory picks what is recent and similar to the moment. We built a memory where seeing a person pulls back a memory linked to that person, even an old one. Our claim was that this linked memory helps the agent more than the recent memory it pushes out.

To test it we needed a world where agents build a history, part and meet again. We used an open simulation called TerraLingua and spent most of the project tuning it. We then showed people pairs of memories, blind, and asked which one helps more.

On the cards from our first 30 worlds the claim is not supported: the linked memory won 5 scenes and lost 9. We can show two reasons. Only three memories fit in the prompt, so an old memory has to beat three fresh ones. And those worlds almost never produced a reunion between two beings with a history.

This week we staged reunions one partner at a time and got 18 and 32 of them in two worlds. There a memory of the partner came back at 35 of 50 returns, against 13 with no links. The first grades on those cards are even: 7 linked, 8 recent, 3 about the same, from one grader on 18 of 54 scenes.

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
| Pairs | A world where each being meets one fixed partner from the other village, alone |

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

**Does any formula do what you wanted?** On replay, yes. At 97 reunions `returning` brought the old memory back 52 times. No links 14, chained 13, ACT-R 31. At the 50 staged reunions in the pairs worlds it showed a memory of the partner 35 times, against 13 with no links.

**Why three slots? Would more slots fix it?** Three keeps the prompt short. We have not run worlds with more. Replay can test it for free. More slots would let the old memory in, and then the question becomes whether the model uses it.

**What are the two clocks?** A memory stops being shown after about 10 turns, because newer ones take the three slots. It only fades under the cutoff after 40 to 60 turns. So an old memory is crowded out long before it is forgotten.

**How does ACT-R compare?** We wrote the ACT-R equation as odds so it fits the same frame. On replay it brought the old memory back at 31 of 97 reunions. In the village world it did best (63 of 88), but it also brings back two-turn-old memories. Graded scenes from ACT-R went 4 linked, 4 recent, 2 same and 4 split. Scenes from `returning` went 1 linked, 4 recent and 1 split.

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

**Why could you not get stakes and reunions in one world?** In our first 30 worlds, hunger made beings deal with each other, but the ones who dealt were family and family stays together. A calendar made them part and return, but with plenty of food they stopped dealing, and with scarce food most died (13 alive at turn 40, 5 at turn 80). Staging reunions one partner at a time fixed this. See the pairs questions below.

**How many reunions with a past did you get?** In the first 30 worlds, 27 have none and no busy world has more than 4. A fair test needs about 20. The two pairs worlds have 18 and 32.

**One world has 26. Why not use it?** `world_hou_fixes` is an older-engine world with a busy score of 1.9. Two pairs traded gifts in the first turns and then met every 22 to 25 turns around one food area. It is too quiet to grade.

**What is the pairs setting?** Two villages, and only one has food while they are apart. At a gathering each being is set down alone with one fixed partner from the other village, on ground where nothing grows. The fed one is told its partner looks weak, and it gives. They part for 24 turns and meet again, four times in a 180-turn world.

**Why one partner at a time?** When all eight met at once, four beings came back together and every memory of the gathering named everyone. There the memory of the gift came back at 0 of 24 returns. A reunion has to be one being coming back, to a scene about that being.

**What happened in the two pairs worlds?** Both ran 180 turns on `gpt-5-mini` with `returning` live. `pairs_returning_1` cost $1.60 and had 18 returns with a past. `pairs_returning_3` cost $1.86, used food worth 12 and told a being when its weak partner came back into sight. All 8 beings lived, they gave 94 gifts, and there were 32 returns with a past. Nothing was tuned on that world.

**Why did the first pairs world lose five beings?** The lean village had no food for 48 turns in a row, so five of eight beings starved. The pairs thinned out and the last gathering had no pair with a past. So the second world raised food from 8 to 12, and everyone lived.

**What did the memory do there?** By replay, a memory from the last time with the partner was shown on the return turn at 35 of 50 returns with `returning`, against 13 with no links. ACT-R got 39, but it changed the prompt about ten times as often.

**Why does the deal come back less often than the parting words?** The memory of the gift itself came back at 13 of 50 returns with `returning` and 5 with no links. For each being in view, `returning` spares one memory from the crowd penalty, the one with the strongest link, and the newest link is always a little stronger. So it usually brings back the last turn together. A rule that spares a memory of a deal first, tried once on a world it was not tuned on, gave 11 of 32 against 8. That gain is small, so we did not adopt it.

**Is this result graded?** Partly. The counts above are by replay, which shows what came to mind and not whether it helped. Andre has graded 18 of the 54 scenes in `pairs_v1`: linked 7, recent 8, about the same 3. Ben and Ryan have not graded this set yet, so it is a pattern to test and not a result.

**Where did the linked memory win?** Every one of the 7 wins is at a return. Where the linked memory is the gift itself (the being gave or was given energy) it won 4 of 4. Where it is another turn with the partner it won 3 of 10. Away from a return it won 0 of 4. Two wins to know: Finn sees Esme again at turn 60 and gets back the turn Esme gave him 10 energy, in place of a turn from 2 turns ago. Esme sees Finn again at turn 96 and gets back her own gift of 10 to him from 69 turns before.

**How does a linked memory get back in?** It was not forgotten. On the 61 pair cards from returns the linked memory was 25 turns old at the median, and 60 of 61 still scored above the 0.15 cutoff alone. Newer memories had taken the three slots. The link lifts the median score from 0.45 to 0.74, which wins a slot back.

**Did the linked memory change what a being did?** We cannot say yet. There are cases that look like it: Ada gets back the turn she gave Ben 5 energy and gives him 5 again with almost the same words. On the 45 turns where a link put a memory in the prompt, the reply reused three words in a row found only in that memory on 13 turns, against 5 for the memory it pushed out. But memories of the same meeting that were not shown matched about as often (12 of 93 against 10 of 62), so a being says the same kind of thing to the same partner either way. Giving did not go up: 1 of 9 with the gift memory shown, 4 of 15 with no memory of the partner. The test that settles it is the same turn run with and without the memory. It is not run.

**Was there any turn where a being used something only the linked memory told it?** One clean one. We checked all 2,268 turns, in 43 worlds, where a link put a memory in the prompt. 334 of those memories held a place or a named thing found nowhere else in what the being saw, heard or had noted. The being used it in its next three turns 16 times, against 12 of 604 by chance for memories that were never shown. Nine of the ten turns behind that were memories 1 to 4 turns old. The old one is Esme in `pairs_returning_1`, turn 96: the link brings back a turn from 25 turns before where Finn planned to move with her toward (0,3), and next turn she says she will follow him toward (0,3). That place was nowhere else in her prompt.

**Why did a memory of food not change what a being did?** Three reasons. Each being writes its own notes every turn and gets them back next turn, and food it has seen and its plan go there. On the demo turn Iris walks to food because her own note says to collect (0,1), not because of the linked memory. Positions are given relative to the being, so a food location from 25 turns ago points at the wrong cell, and the food is usually eaten. And a link brings back the last time with that being, which is mostly talk. What lasts and is not in the notes is who gave, who stole and what was promised. That is where the linked memory won with graders, 4 of 4.

**Was there a failed try?** Yes. `pairs_returning_2` stopped itself at turn 37 for 36 cents because nobody gave. The weak bar had been raised, so beings were announced as weak at home and the partner was never told.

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

**Who graded?** The three of us. Each graded all 23 of their cards in the set from the earlier worlds (`anchor_v4`). On the new set from the pairs worlds (`pairs_v1`) Andre has graded 18 of 54 scenes so far.

**What was the result?** Of 25 scenes the recent memory won 9, the linked memory won 5, 3 were about the same, 7 had graders split and 1 was never shown to a grader. Andre picked linked 9 times and recent 9 times. Ryan picked linked 5 and recent 14. Ben picked linked 4, recent 7, and same or neither 12.

**Is 5 against 9 significant?** No. On the 14 scenes with a winner a sign test gives p of about 0.42. We say there is no support for the claim. We do not say links hurt.

**How much do graders agree?** No two of us gave the same answer on more than 9 of 23 scenes. Andre and Ryan agreed on 9 of 23 (kappa 0.09), Andre and Ben on 8 of 22 (kappa 0.17), and Ben and Ryan on 3 of 22 (kappa below zero). That is close to no agreement, and it is a finding. "Which memory helps" is not something people share a standard for yet.

**Why do graders disagree?** The two memories on a card often read alike. They share 42 in 100 words, because a memory is a whole turn and turns near each other look the same. On the card in the deck the three of us gave three different answers.

**Can graders tell which memory is recent?** Often. The cards hide ages, yet in 5 of Ryan's 14 picks for the recent memory the written reason was that it looked more recent.

**Why human graders and not an LLM judge?** We tried one. Two models agreed with each other at kappa 0.15 on 31 cards, so we used people.

**Why are 7 scenes split?** Because the three graders disagree, not because votes are missing. All three of us finished, and on those scenes our votes point different ways.

**What would a better measure be?** What the being does. At a return with a past, does it give back, or keep away from someone who stole from it? The pairs worlds now have such returns, and nobody has measured this on them yet. Ryan built an offline pilot for it and tested it on invented examples.

## 6. The result and what is next (anyone)

**So did the project fail?** The claim was not supported. The memory and the grading work, and we can say why the test on the earlier worlds was not fair: three slots, and beings with no history. A negative result with a measured cause is a result. The pairs worlds fix the second cause, and their grades are the open question.

**Did you know the world would be the hard part?** We knew from the start that the claim needs history and reunions, and we tuned for it from October. What came late was one number that counts it. Returns with a past was first measured on December 3.

**What would you do differently?** Count returns with a past on the first world, before building more formulas. And compare simulations before choosing one.

**What is left before the final paper?**

1. Finish grading the staged reunions (18 of 54 scenes done by one grader): the `pairs_v1` cards, at http://127.0.0.1:5057/rescued?set=pairs_v1 after `make grade`.
2. Longer lives and longer worlds, so two beings can build a past (`--agent_lifespan 300` has not been run).
3. A bigger model.
4. Another simulation that starts agents with relationships.
5. Bring back the deal, not the parting words, then check what a being does after it remembers.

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
8. Why did the first 30 worlds give stakes or reunions and never both, and what changed that?
9. What does a grader see on a card, and what is hidden?
10. What was the result, and is it significant?
11. What are the two reasons the linked memory lost?
12. What are the first two things we would try next?
