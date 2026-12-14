# Falls back to the TerraLingua venv when there is no root .venv
PYTHON ?= $(firstword $(wildcard .venv/bin/python3) code/terralingua/.venv/bin/python)
NAME ?= hou_sim
TICKS ?= 50

ENGINES = code/terralingua code/terralingua-relational-memory

# One time, after cloning: both engines, each in its own .venv, and a place for your key.
# Uses uv when it is installed, python3 otherwise. Safe to run again.
setup:
	git submodule update --init --recursive
	for d in $(ENGINES); do test -d $$d/.venv || { \
	  if command -v uv >/dev/null; then uv venv --python 3.13 $$d/.venv && uv pip install --python $$d/.venv/bin/python -e $$d -r requirements.txt -r code/hou_memory/requirements.txt; \
	  else python3 -m venv $$d/.venv && $$d/.venv/bin/python -m pip install -e $$d -r requirements.txt -r code/hou_memory/requirements.txt; fi; } || exit 1; done
	test -f code/terralingua/.env || cp code/terralingua/.env.example code/terralingua/.env
	@echo "Done. For model runs, put your OpenAI key in code/terralingua/.env. Then: make check"

# Every test on both engines. No key, no model, no cost.
check:
	for d in $(ENGINES); do (cd code/hou_memory && ../../$$d/.venv/bin/python -m unittest discover -p 'test_*.py') || exit 1; done
	cd scripts && ../code/terralingua/.venv/bin/python -m unittest test_rescued_cards test_trial test_grades test_figures

# Proxy plus our memory runner on the newer engine: make run NAME=world7 TICKS=300
# CONDITION=actr runs a formula from code/hou_memory/variants.py in place of chained
# FLAGS changes a setting for this run only: make run NAME=try1 TICKS=50 FLAGS="--food_spawn_rate 2 --init_agents 6"
# FULL_AUDIT=1 saves every link path of every memory on every turn, as worlds did before 2026-12-04. Several times the size.
run: code/__main__.py
	MEMORY_CONDITION=$(CONDITION) $(PYTHON) $< $(NAME) $(TICKS) $(FLAGS)

# Same, with two villages that live apart and meet at gatherings (code/hou_memory/villages.py)
run-villages: code/__main__.py
	MEMORY_CONDITION=$(CONDITION) $(PYTHON) $< $(NAME) $(TICKS) villages $(FLAGS)

# Same, with two walled sectors and a move every 30 turns that splits beings with a past (code/hou_memory/sectors.py)
# make run-sectors NAME=sectors_1 TICKS=200
run-sectors: code/__main__.py
	MEMORY_CONDITION=$(CONDITION) $(PYTHON) $< $(NAME) $(TICKS) sectors $(FLAGS)

# A short try at a world that is stopped as soon as a check fails, so a bad idea costs cents, not $2.
# Several can run at once. Each leaves a record in trials/. How to use it: .claude/skills/reunion-trial/SKILL.md
#   code/terralingua/.venv/bin/python scripts/trial.py --help
# Every trial so far, also written to docs/REUNION_TRIALS.md:
.PHONY: trials
trials:
	code/terralingua/.venv/bin/python scripts/trial.py --table

# How a recorded world did: busy enough to grade, how many returns, what it cost.
# make report RUNS="try1 returning_2"
report:
	cd code/hou_memory && ../terralingua/.venv/bin/python world.py $(RUNS)

# How long a memory lasts on its own and with links, by its age. This is where the bar for a return comes from.
ages:
	code/terralingua/.venv/bin/python scripts/memory_by_age.py $(RUNS)

# What the grades say so far: each grader, each formula, how often graders agree, where they split and why.
# First loads everyone's grades from shared_grading/, so after a git pull this shows the whole team.
# The new return cards: make results SET=pairs_v1
SET = anchor_v4
results:
	code/terralingua/.venv/bin/python scripts/grades.py
	cd code/hou_memory && ../terralingua/.venv/bin/python judging.py $(SET)

# The figures in the final report, rebuilt from the grades and the recorded worlds into output/figures/. No model, about 8 minutes.
# Only some: make figures FIGURES="grades example"   (see the top of scripts/figures.py)
.PHONY: figures
figures:
	code/terralingua/.venv/bin/python scripts/grades.py
	code/terralingua/.venv/bin/python scripts/figures.py $(FIGURES)

# Put your grades where the team can get them: make share-grades NAME=andre   then commit and push shared_grading/
# Makes shared_grading/<name>_<set>_<DDMM>.tar.gz, with the day of your last grade. A few kilobytes, grades only.
share-grades:
	code/terralingua/.venv/bin/python scripts/grades.py --pack $(NAME)

# Same as report, plus a model's short account of what happened in each world (about a cent each)
story:
	cd code/hou_memory && ../terralingua/.venv/bin/python world.py $(RUNS) --story

# Recorded worlds are too big for git, so they are kept on the repo's "worlds-slim" release, one file each.
# The 30 worlds as first recorded, with every link path saved, are on the "worlds" release: make worlds WORLDS_TAG=worlds
# Get some: make worlds RUNS="returning_2 villages_2"   (the names are in docs/WORLD_LOG.md)
WORLDS_DIR = code/terralingua/logs_dev/logs
WORLDS_TAG = worlds-slim
WORLDS_URL = https://github.com/bloohunnits/human-like-agent-simulation/releases/download/$(WORLDS_TAG)
worlds:
	mkdir -p $(WORLDS_DIR)
	for w in $(RUNS); do test -d $(WORLDS_DIR)/$$w && { echo "$$w is already here"; continue; }; \
	  curl -fL --progress-bar $(WORLDS_URL)/$$w.tar.gz | tar -xz -C $(WORLDS_DIR) || exit 1; echo "$$w is in $(WORLDS_DIR)/$$w"; done

# Put a world you ran where the team can get it: make share RUNS=deal1   (needs the gh command, signed in)
# Leaves out the resume checkpoints. Refuses a name that is already taken. The packed file stays in logs/.
share:
	mkdir -p logs
	for w in $(RUNS); do \
	  COPYFILE_DISABLE=1 tar --exclude='*.pkl' --exclude='*.pkl.tmp' -czf logs/$$w.tar.gz -C $(WORLDS_DIR) $$w && \
	  gh release upload $(WORLDS_TAG) logs/$$w.tar.gz -R bloohunnits/human-like-agent-simulation || exit 1; done

# The pages: what happened in a world at http://127.0.0.1:5057/world, grading at /rescued
grade:
	$(PYTHON) code/hou_memory/webapp.py

# Same, on the older engine with the settings of the graded anchor_v1 worlds
run-anchor: code/__main__.py
	$(PYTHON) $< $(NAME) $(TICKS) anchor

# Proxy plus the fork's paper_core demo
run-fork: code/__main__.py
	$(PYTHON) $< fork


clean:
	-rm -rf logs/*

# Memory math alone on recorded runs, no sim and no model:
# make replay RUNS="paper_mini_300 newengine_2" VARIANTS="chained noisy_or"
RUNS ?= newengine_2
VARIANTS ?= hou learned chained
replay:
	cd code/terralingua && .venv/bin/python ../hou_memory/replay.py $(RUNS) --variants $(VARIANTS)

# The same variants scored on the human-graded memories:
# make grades VARIANTS="hou chained actr"
grades:
	cd code/terralingua && .venv/bin/python ../hou_memory/grade_check.py --variants $(VARIANTS)
