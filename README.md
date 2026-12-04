# Human-like agent simulation

Relational memory for agents in multi-agent simulations. Direct retrieval and associations have separate forgetting and rehearsal processes. We test whether associations recover appropriate context from an agent's own experiences and make its remembering and behavior more believable.

CMSC473/673 project: Andre Atkins, Ben Sadorra and Ryan Shechtman. The [course proposal](proposal/proposal.pdf) supplies the original research context. The implementation and current design describe the active experiment.

## Where things stand (2026-12-03)

- **Built:** a memory engine with ten formulas (`code/hou_memory/variants.py`), a sim that runs them live, a replay that scores any formula on a recorded world for free, and a grading page.
- **Graded:** all three of us graded cards. So far a linked memory does not beat the recent memory it replaced. The numbers are in [docs/INTEGRATION.md](docs/INTEGRATION.md) under "First grades".
- **Open:** no world on the newer engine is both busy and full of returns. That is a simulation tuning problem and anyone can work on it. See "Tune a world" below. The newest try, the sectors world, is built and tested without a model but has not been run with one yet.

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
- **Where it lands.** The world is saved in `code/terralingua/logs_dev/logs/try1/`. Worlds are not in git, they are a few hundred MB each.
- **Another model.** Set `MODEL_NAME`, and `OPENAI_BASE_URL` for another provider, before `make run`.

## Tune a world

The claim needs a world where an old memory of someone can matter. `make report` prints the two numbers that say so:

| World | Busy | Returns | What it was |
| --- | --- | --- | --- |
| `newengine_2` | 9.6 | 6 | Scarce food, families |
| `returning_1` | 18.4 | 6 | The same, `returning` formula |
| `returning_2` | 10.4 | 12 | The same, `returning` formula |
| `villages_1` | 0.1 | 88 | Two villages that part and meet on a calendar |
| `villages_2` | 3.6 | 72 | The calendar on the scarce-food settings |
| `sectors_1` | not run yet | not run yet | Walled Feast and Famine sectors, and a move every 30 turns |

- **Busy** is how many turns in 100 are a gift, a theft, a note or a child request and not a step. Under 5 the world is too quiet to grade.
- **Returns** is how many times a being sees someone again after more than 20 turns apart.

Free worlds are busy with few returns. Calendar worlds have many returns and are quiet. **The goal is one world with both: busy at 5 or more and at least 50 returns.**

A lead: two worlds on the older engine had both. `paper_mini_300` was 6.4 busy with 94 returns and `world_chained_tuned` was 5.8 with 51. Their beings lived 300 turns around one food area. Ours live 100 turns around two. Nobody has tried long lives on the newer engine yet:

```bash
make run NAME=longlife1 TICKS=120 FLAGS="--agent_lifespan 300"
```

How to try a setting:

```bash
make run NAME=try2 TICKS=60 FLAGS="--food_spawn_rate 2 --init_agents 6"
make run-villages NAME=try3 TICKS=60 FLAGS="--food_spawn_rate 1"
make run-sectors NAME=try4 TICKS=60 FLAGS="--max_agents 20"
make report RUNS="try2 try3 try4"
```

- The settings and why each one is there are in `HOU_SIM_ARGS`, `VILLAGE_SIM_ARGS` and `SECTOR_SIM_ARGS` in `code/__main__.py`. `FLAGS` changes any of them for one run.
- The rules of the world are small Python files: families in `code/hou_memory/lineage.py`, the village calendar in `code/hou_memory/villages.py`, the walled sectors in `code/hou_memory/sectors.py`.
- What was tried and why it failed is in [docs/INTEGRATION.md](docs/INTEGRATION.md) under "The villages world". The short version: beings that are set down on food never go hungry, and a world with no hunger has no gifts and no children. The sectors world is the next try at both, and is described under "The sectors world" in the same file.
- When a world looks good, tell the team in the group chat. Its cards go on the grading list with `scripts/rescued_cards.py`.

To compare formulas on a world you already ran, with no model and no cost:

```bash
make replay RUNS=try1 VARIANTS="hou chained actr returning"
```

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
- Your answers are saved on your own machine in `output/analysis/rescued/anchor_v4/` as `pairs_<name>.csv` and `ratings_<name>.csv`. They are not in git. When you finish, send those two files to Andre.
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
