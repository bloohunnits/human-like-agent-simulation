# Human-like agent simulation

Relational memory for agents in multi-agent simulations. Direct retrieval and associations have separate forgetting and rehearsal processes. We test whether associations recover appropriate context from an agent's own experiences and make its remembering and behavior more believable.

CMSC473/673 project: Andre Atkins, Ben Sadorra and Ryan Shechtman. The [course proposal](proposal/proposal.pdf) supplies the original research context. The implementation and current design describe the active experiment.

## Where things stand (2026-12-03)

- **Built:** a memory engine with ten formulas (`code/hou_memory/variants.py`), a sim that runs them live, a replay that scores any formula on a recorded world for free, and a grading page.
- **Graded:** all three of us graded cards. So far a linked memory does not beat the recent memory it replaced. The numbers are in [docs/INTEGRATION.md](docs/INTEGRATION.md) under "First grades".
- **Why:** the worlds give the claim almost no chance. Beings who come back after a long time are strangers. At most 4 returns in a world are between beings with a past.
- **Open:** a world that is busy and has returns between beings with a past. That is a simulation tuning problem and anyone can work on it. See "Tune a world" below.
- **What we tried so far:** every step and its result, in order, is in [docs/TIMELINE.md](docs/TIMELINE.md). Every world, every change to the simulation and what we learned is in [docs/WORLD_LOG.md](docs/WORLD_LOG.md).
- **The final talk:** the plan is in [docs/PITCH_PLAN.md](docs/PITCH_PLAN.md). The rubric map and run of show are in [docs/TALK_PREP.md](docs/TALK_PREP.md). Questions and answers to practice are in [docs/STUDY_GUIDE.md](docs/STUDY_GUIDE.md). What an outsider would ask (the stack, what goes in and out of the model, how it fits together) is in [docs/QA_CHEAT_SHEET.md](docs/QA_CHEAT_SHEET.md).

## Run it yourself

This takes you from a clone to your own world. Mac and Linux work as written. On Windows the grading page works as is. The sim needs WSL there, which nobody has tried yet.

```bash
git clone https://github.com/bloohunnits/human-like-agent-simulation.git
cd human-like-agent-simulation
make setup
make check
```

`make setup` builds both engines, each in its own `.venv`. It takes a few minutes and about 3 GB. `make check` runs every test with no key and no cost. Both were tested on a fresh clone on 2026-12-03, with `uv` and with plain Python 3.12.

A world needs a model, so put your OpenAI key in `code/terralingua/.env`. Then:

```bash
make run NAME=try1 TICKS=30
make report RUNS=try1
```

- **Cost.** 30 turns cost about 50 cents with the default model (`gpt-5-mini`). A full 300-turn world costs $1.50 to $2.
- **If the key is wrong or the account is empty**, the run stops before the world starts and says which.
- **Read what happened.** Run `make grade` and open http://127.0.0.1:5057/world. The page shows the world in plain words: the two numbers, a table of every 20 turns, every gift, theft, note, child request, birth, death and return, and each being's life. Click a line to see what that being saw, heard, remembered and did on that turn. It reads the logs, so it is free and it works while a world is still running.
- **Where it lands.** The world is saved in `code/terralingua/logs_dev/logs/try1/`. Worlds are not in git, they are tens to a few hundred MB each. `make share RUNS=try1` puts yours where the team can get it, and `make worlds RUNS=returning_2` gets one of ours.
- **Another model.** Set `MODEL_NAME`, and `OPENAI_BASE_URL` for another provider, before `make run`.

## Tune a world

The claim needs a world where an old memory of someone can matter. `make report` prints the numbers that say so:

| World | Busy | Returns | Returns with a past | What it was |
| --- | --- | --- | --- | --- |
| `newengine_2` | 9.6 | 6 | 0 | Scarce food, families |
| `returning_1` | 18.4 | 6 | 0 | The same, `returning` formula |
| `returning_2` | 10.4 | 12 | 2 | The same, `returning` formula |
| `villages_1` | 0.1 | 88 | 4 | Two villages that part and meet on a calendar |
| `sectors_1` | 15.8 | 14 | 4 | Two walled sectors, and a move every 30 turns that splits beings with a past. 120 turns, not 300 ([docs/SECTORS.md](docs/SECTORS.md)) |

- **Busy** is how many turns in 100 are a gift, a theft, a note or a child request and not a step. Under 5 the world is too quiet to grade.
- **Returns** is how many times a being sees someone again after more than 20 turns apart.
- **Returns with a past** is how many of those are between two beings where one gave to, took from or asked the other for a child before they parted. Only these give an old memory something to say.

That last column is the finding. Beings who deal with each other stay together, and the beings who come back are strangers. **The goal is a world that is busy at 5 or more with at least 20 returns with a past.** No busy full world has more than 4. One quiet older world has 26, see [docs/WORLD_LOG.md](docs/WORLD_LOG.md).

**New on December 5:** a 68-turn trial, `try_harvest_5`, has 14 returns with a past with all 8 beings alive and busy at 15.1. A second trial, `try_pairs_1`, stages each gathering as one partner at a time. There our formula brings back a memory of the partner at 5 of 6 returns, against 1 of 6 with no links. Two full worlds on those settings, `pairs_returning_1` and `pairs_returning_3`, have 50 returns with a past between them, and a memory of the partner was shown at 35 of them with our formula against 13 with no links. Its cards are a new set, `pairs_v1`: after `make grade`, open http://127.0.0.1:5057/rescued?set=pairs_v1. Every trial is in [docs/REUNION_TRIALS.md](docs/REUNION_TRIALS.md). To run trials yourself, or have your Claude agent run them, see [.claude/skills/reunion-trial/SKILL.md](.claude/skills/reunion-trial/SKILL.md).

These numbers are fair to pick a world on. They count chances for an old memory to matter. They never look at which formula won or at a grade, and the bars were set before the world was run.

Three ways in, one for each of us to own:

1. **Stage the deal, then the parting.** The village calendar already makes beings part and return (`code/hou_memory/villages.py`). What is missing is hunger at the gathering, so the two villages give and take before they part. Start here:

   ```bash
   make run-villages NAME=deal1 TICKS=60 FLAGS="--food_spawn_rate 1"
   ```

2. **Longer lives.** Two worlds on the older engine had many returns (`paper_mini_300` had 94, `world_chained_tuned` had 51). Their beings lived 300 turns. Ours live 100. Nobody has tried long lives on the newer engine:

   ```bash
   make run NAME=longlife1 TICKS=120 FLAGS="--agent_lifespan 300"
   ```

3. **A bigger model.** The beings run on `gpt-5-mini` with low effort and forget instructions. Run the same world on a stronger model and compare the two reports. Check the price first, a bigger model costs more per turn:

   ```bash
   MODEL_NAME=<model> make run NAME=bigmodel1 TICKS=30
   ```

The sectors world is a fourth try at the same thing (`code/hou_memory/sectors.py`). Two walled sectors, and every 30 turns, without warning, a move sends beings with a past to the other sector. `sectors_1` had the most returns with a past of any busy world, but its beings died off from turn 60. What it did and why is in [docs/SECTORS.md](docs/SECTORS.md):

   ```bash
   make run-sectors NAME=sectors2 TICKS=120
   ```

How to work on any of them:

- Every run ends with its numbers and a short account of what happened, written by a model for about a cent. `NO_STORY=1` skips the account.
- Open http://127.0.0.1:5057/world (after `make grade`) to see why a world fell short. Each return line says whether the two have a past and what it was.
- The settings and why each one is there are in `HOU_SIM_ARGS`, `VILLAGE_SIM_ARGS` and `SECTOR_SIM_ARGS` in `code/__main__.py`. `FLAGS` changes any of them for one run.
- What was tried and why it failed is in [docs/INTEGRATION.md](docs/INTEGRATION.md) under "The villages world" and "The sectors world", and for sectors in [docs/SECTORS.md](docs/SECTORS.md).
- When a world passes both bars, tell the team. Its cards go on the grading list with `scripts/rescued_cards.py`.

To compare formulas on a world you already ran, with no model and no cost:

```bash
make replay RUNS=try1 VARIANTS="hou chained actr returning"
```

## Working with a coding agent

You do not need one, but it helps. Any coding agent that works in a folder (Cursor, Claude Code, Copilot) can run these commands, read a world and change a rule for you. [AGENTS.md](AGENTS.md) tells it what this repo is, which commands cost money and what never to commit. Open the repo in the agent and ask in plain words, for example "run a 30 turn trial with longer lives and tell me how it did".

Two ways to get one for free, as of 2026-12-03. Check the pages for current limits:

- **GitHub Copilot** is free for verified students through [GitHub Education](https://education.github.com/pack) and has an agent mode in VS Code.
- **Cursor** has a free Hobby plan with a small number of agent requests a month ([pricing](https://cursor.com/pricing)).

## Grade the cards

Grading needs no API key, no TerraLingua install and no recorded worlds. Tested on a fresh clone with Python 3.12 on 2026-11-24.

```bash
git clone https://github.com/bloohunnits/human-like-agent-simulation.git
cd human-like-agent-simulation
python3 -m venv .venv
.venv/bin/python -m pip install -r code/hou_memory/requirements.txt
.venv/bin/python code/hou_memory/webapp.py
```

Then open http://127.0.0.1:5057/rescued and type your first name (Andre, Ben or Ryan). On Windows the Python is `.venv\Scripts\python`.

- The first start downloads a small language model and takes a minute or two. Wait for the line "Rescued set and judge".
- The page shows how many cards are left and saves each answer as you go. Stop any time and start the server again later: it opens on your next card.
- `make grade` starts the same server once `make setup` has run. The same server has the page that reads a world, at `/world`.
- `make results` prints what the grades say so far: each grader, each formula, how often graders agree, and the scenes where they split with each reason. It first loads everyone's grades from `shared_grading/`, so run `git pull` before it.
- `make figures` rebuilds every figure and table in the Results section of the final report into `output/figures/`, with no model and no cost. The top of `scripts/figures.py` says which figure is which and which worlds to download first.
- Your answers are saved on your own machine in `output/analysis/rescued/anchor_v4/` as `pairs_<name>.csv` and `ratings_<name>.csv`. When you finish, or any time you want the team to have them, run `make share-grades NAME=yourname`, then commit and push `shared_grading/`. The file is named `<name>_<set>_<DDMM>.tar.gz` with the day of your last grade, and a newer one replaces your older one.
- To pick up new cards later, run `git pull` and start the server again. Finished cards stay finished.
- Do not open the page with `?admin` until you are done. That view shows which memory is which.

If everyone is on the same wifi, one person can run `.venv/bin/python code/hou_memory/webapp.py --host 0.0.0.0` and the others open `http://<that computer's address>:5057/rescued`. Then all answers land on one machine and nobody sends files.

How the list is built is in [docs/INTEGRATION.md](docs/INTEGRATION.md), under "The grading list".

## How the memory works

A being sees someone or something, and that can bring back a linked memory even when the memory has faded too far to come back on its own. The link has its own clock and fades too. Each formula in `code/hou_memory/variants.py` is one way to score that: `hou` uses no links, and `learned`, `chained`, `actr` and `returning` each use links differently. [docs/INTEGRATION.md](docs/INTEGRATION.md) explains each one and what we measured.

The deck and the September write-ups describe the proposal: [team catch-up](docs/TEAM_CATCHUP.md), [PowerPoint](output/presentations/relational-memory-proposal-v12.pptx), [PDF](output/presentations/relational-memory-proposal-v12.pdf), [handoff from September](HANDOFF.md).

## Repository map

| Location | Purpose |
| --- | --- |
| `code/hou_memory/` | Retrieval engine, simulation wrapper, tests, audit UI and configs |
| `code/terralingua/` | TerraLingua upstream submodule |
| `code/terralingua-relational-memory/` | Ben's fork of a newer TerraLingua. Every new world runs on it |
| `code/integration_layer/` | Ben's proxy between TerraLingua and the model |
| `code/memory_storage/` | Ben's databases for chat logs and vector embeddings |
| [Implementation](docs/ASSOCIATIVE_IMPLEMENTATION.md) | Setup, run commands, defaults and integration limits |
| [Memory design](docs/INDEPENDENT_GRAPH_MEMORY_DESIGN.md) | Equations and design history |
| `scripts/` | Reproducible examples and logical audit |
| `scripts/presentation/` | Presentation source and export instructions |
| `output/presentations/` | Current presentation, PDF, text, notes and GIF |
| `output/analysis/` | Numerical fixtures, chart exports and validation receipt |
| `proposal/` | Original course proposal and bibliography |

Earlier directions remain in [the archived overview](docs/archive/EARLY_PROJECT_OVERVIEW.md), [historical handoff](docs/archive/HANDOFF_PRE_V12.md), and the ACT-R design documents. They are context, not the current experiment specification.
