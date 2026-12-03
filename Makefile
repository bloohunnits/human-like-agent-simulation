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
	cd scripts && ../code/terralingua/.venv/bin/python -m unittest test_rescued_cards

# Proxy plus our memory runner on the newer engine: make run NAME=world7 TICKS=300
# CONDITION=actr runs a formula from code/hou_memory/variants.py in place of chained
# FLAGS changes a setting for this run only: make run NAME=try1 TICKS=50 FLAGS="--food_spawn_rate 2 --init_agents 6"
run: code/__main__.py
	MEMORY_CONDITION=$(CONDITION) $(PYTHON) $< $(NAME) $(TICKS) $(FLAGS)

# Same, with two villages that live apart and meet at gatherings (code/hou_memory/villages.py)
run-villages: code/__main__.py
	MEMORY_CONDITION=$(CONDITION) $(PYTHON) $< $(NAME) $(TICKS) villages $(FLAGS)

# How a recorded world did: busy enough to grade, how many returns, what it cost.
# make report RUNS="try1 returning_2"
report:
	cd code/hou_memory && ../terralingua/.venv/bin/python world.py $(RUNS)

# How long a memory lasts on its own and with links, by its age. This is where the bar for a return comes from.
ages:
	code/terralingua/.venv/bin/python scripts/memory_by_age.py $(RUNS)

# What the grades say so far: each grader, each formula, how often graders agree, where they split and why.
# Reads every pairs_<name>.csv in output/analysis/rescued/anchor_v4/. To add someone's grades, put their two files there.
results:
	cd code/hou_memory && ../terralingua/.venv/bin/python judging.py

# Same as report, plus a model's short account of what happened in each world (about a cent each)
story:
	cd code/hou_memory && ../terralingua/.venv/bin/python world.py $(RUNS) --story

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
