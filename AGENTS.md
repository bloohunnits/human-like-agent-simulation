# For coding agents

Read this first if you are Cursor, Claude Code, Copilot or any other coding agent working in this repo. It is also a fair summary for a person.

## What this is

A class project on memory for simulated beings. Beings live in a small survival world run by an LLM. Our memory engine decides which past turns each being is reminded of. The claim under test: a memory linked to someone a being sees again helps more than the recent memory it replaces. [README.md](README.md) says where things stand.

## Commands

| Command | What it does | Cost |
| --- | --- | --- |
| `make setup` | Builds both engines after a clone | Free |
| `make check` | Every test, on both engines | Free |
| `make run NAME=x TICKS=30` | Runs a world. Ends with its numbers and a short account of what happened | About 50 cents for 30 turns, $1.50 to $2 for 300 |
| `make run ... FLAGS="--food_spawn_rate 2"` | The same with a setting changed for this run | Same |
| `make run-villages NAME=x TICKS=60` | A world where two villages part and meet on a calendar | Same |
| `make worlds RUNS="x y"` | Download worlds the team already ran (about 5 to 45 MB each) | Free |
| `make report RUNS="x y"` | How recorded worlds did: busy, returns, returns with a past, cost | Free |
| `make story RUNS=x` | The report plus a model's account of what happened | About a cent a world |
| `make replay RUNS=x VARIANTS="hou actr returning"` | Scores other memory formulas on a recorded world | Free |
| `make grade` | The pages: `/world` reads a world, `/rescued` is the grading page | Free |
| `make results` | What the grades say so far | Free |

## Where things are

- `code/__main__.py`: starts a run. `HOU_SIM_ARGS` and `VILLAGE_SIM_ARGS` hold the settings and say why each is there.
- `code/hou_memory/associative_memory.py` and `variants.py`: the memory engine and its formulas.
- `code/hou_memory/lineage.py` and `villages.py`: the rules of the world (families, the village calendar).
- `code/hou_memory/world.py`: reads a recorded world into plain facts. `judging.py`: the grading list and results.
- `code/hou_memory/webapp.py` and `static/`: the pages.
- `scripts/rescued_cards.py`: builds grading cards from recorded worlds.
- `code/hou_memory/audit_log.py`: what is saved of a being's memory record each turn. Tools read these files, so check `docs/INTEGRATION.md` "What a world saves" before changing it.
- `code/terralingua/logs_dev/logs/<name>/`: recorded worlds. Not in git. `make worlds RUNS=name` gets one the team ran, `make share RUNS=name` uploads one you ran.
- `docs/INTEGRATION.md`: the lab notebook. Every finding with its date. `docs/PITCH_PLAN.md`: the plan for the final talk.

## Rules

- **Ask the person before anything that costs money.** A world run and `make story` call a paid model. Say the cost first.
- **Never print or commit a key.** Keys live in `code/terralingua/.env`.
- **Never commit grade files** (`ratings_<name>.csv`, `pairs_<name>.csv`) or recorded worlds. Worlds go on the release with `make share`.
- **Do not change the grading set** (`output/analysis/rescued/anchor_v4/`) in a way that resets anyone's progress.
- **Work on a branch and open a pull request.** Run `make check` first.
- **Pick worlds only by numbers that do not look at the result.** Busy, returns and returns with a past count chances for an old memory to matter. Never pick a world by which formula won its grades.
- **Write plainly.** Short sentences, simple words, no jargon.

## Common jobs

- **Tune a world.** Run a short trial with `FLAGS`, then `make report`. The goal is a world that is busy (5 or more) with at least 20 returns between beings who have a past. Open `/world` to see why a world fell short.
- **Add a memory formula.** Subclass `AssociativeMemory` in `code/hou_memory/variants.py`, add it to `VARIANTS`, then `make replay` it against the others for free.
- **Change a rule of the world.** `lineage.py` and `villages.py` are small. `test_lineage.py` and `test_villages.py` run them with no model.
- **Add someone's grades.** Put their two CSV files in `output/analysis/rescued/anchor_v4/`, then `make results`.
