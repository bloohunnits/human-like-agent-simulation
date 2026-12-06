---
name: reunion-trial
description: Run short, cheap, early-stopped tries at a TerraLingua world to find settings where beings deal with each other, part for more than 20 turns and meet again ("returns with a past"). Use this whenever someone asks to tune the simulation, try a world setting, get more reunions or returns, test an idea for the villages or the calendar, or run several world experiments at once, even if they do not say "trial". It covers how to pick the one thing to change, how to set the checks that stop a world early, how to keep to the shared budget, and how to record what happened so the next agent does not repeat it.
---

# Reunion trials

## What we are looking for

Our memory brings back an old memory of someone when that someone comes back into view. To test it we need a world where two beings **deal with each other** (a gift, a theft or a child request), **part for more than 20 turns**, and **see each other again**. We call that a return with a past.

The goal for a full world is **busy at 5 or more and at least 20 returns with a past**. No busy world has more than 4. Thirty full worlds at about $2 each got us there, so now we try ideas in short trials and stop each one the moment it cannot work.

A trial is a success when, in about 70 turns, it shows returns with a past at two gatherings in a row (or two rounds of meeting again), with most beings still alive. A success earns a full run. That is a person's call, so report it and do not start the full run yourself.

## Before the first trial

1. Read `references/what-we-know.md`. It is one page on what each setting did in the worlds we already paid for. Most ideas that sound new were tried.
2. Print the trials so far: `make trials`. Read the "What we saw" notes. Do not rerun a trial that is already there. Build on it.
3. If you were given a line of ideas to work on (for example "the harvest" or "mixed parents"), stay in it. Other agents are working on the other lines at the same time.

## One trial

```bash
PY=code/terralingua/.venv/bin/python
$PY scripts/trial.py try_exo_2 --villages --turns 70 --round 2026-12-05 \
    --idea "Mixed parents, with room for 6 children, so a child request is always across villages" \
    --need 10:asks:2 --need 34:alive:6 --need 36:with_past:1 \
    -- --max_agents 14 --scenario_options '{"together":8,"apart":24,"mixed_parents":true}'
```

Run it from the repo root, in the background, and read its output when it ends. A 70-turn trial takes about 10 minutes and costs $0.40 to $0.80. It prints one line every 10 turns. If a record still says "running" after its process is gone, finish it with `$PY scripts/trial.py --close <name>`.

- **Name.** `try_<line>_<number>`, new every time. A name is never reused, because every trial keeps its record, the failed ones too.
- **Idea.** One sentence a teammate can read in a table: what is different and why it should help.
- **One change.** Change one thing from the trial you are building on. The same settings can give very different worlds, so with two changes you learn nothing from either.
- **Settings only.** A trial changes flags and scenario options (`references/settings.md`). Do not edit the engine or the rules while trials are running. Other trials load the same files. If an idea needs a new rule, write it in your note and report it.
- **No instructions to the beings.** Every hint we gave them showed up as its own artifact. Told where food grows, they stood beside it "monitoring" until five of eight starved. Change what the world does and let them react.

## Checks: stop at the first turn the idea can fail

`--need TURN:NUMBER:LEAST` is looked at once, when the world reaches that turn. Unless the number is at least that much, the world is stopped and you have paid only for those turns. `--need 36:with_past:1` reads "by turn 36, at least 1 return with a past". The numbers are `alive`, `busy`, `gifts`, `takes`, `asks`, `pairs`, `returns`, `with_past`, `hungry` and `cost` (`$PY scripts/trial.py --help` says what each is).

Work out the turns from the calendar. With a gathering of `together` turns and `apart` turns between:

| The world starts | First gathering | Second gathering (the first returns) | Third |
| --- | --- | --- | --- |
| `"first":"together"` (the default) | turns 0 to together-1 | starts at together+apart | 2×(together+apart) |
| `"first":"apart"` | starts at apart | apart+together+apart | and so on |

`apart` must be 22 or more, since a return needs more than 20 turns out of sight.

Then ask, in order:

1. **Did they deal at the first gathering?** Check two turns after it ends: `asks`, `gifts`, `takes` or `pairs`. With no deal there is no past, and nothing after can fix it. This check costs about ten cents, so always have it.
2. **Are they alive at the second gathering?** `alive` at least 6 at its first turn. Dead beings do not return.
3. **Did a return have a past?** `with_past` at least 1 a few turns into the second gathering.
4. **Is it busy?** `busy` at least 5 near the end. A quiet world cannot be graded.

Put a check a turn or two after the moment it is about, because the runner looks every 10 seconds and a world moves about one turn in that time.

## After it ends

1. Read what happened, not only the numbers: `$PY scripts/trial.py --feed try_exo_2`. Look for who dealt with whom, whether they were in different villages, and what the returns say ("They have no past" or what happened before they parted).
2. Write the note. It is the part the next agent reads:
   ```bash
   $PY scripts/trial.py --note try_exo_2 "4 child requests at the first gathering, all across villages. 2 births. At turn 32 Cleo saw Goro again with their request on record: 3 returns with a past. 2 of 10 dead by turn 60, both parents who paid for a child and then starved apart. Next: more food while apart."
   ```
   Say what happened, why you think so, and the one thing to change next. Plain words, real numbers.
3. Decide the next trial from the note. Stop when you have a success, when you have run the number of trials you were given, or when the budget says no.

## Money

- Trials in one round share one budget. The runner adds up every record in the round, counts a running trial at its cost cap, and refuses to start a trial that would go over. Use the `--round` and `--budget` you were given. Do not raise either.
- `--max-cost` (default $0.80) stops a single trial. A trial costs about $0.0014 for each being on each turn, so 8 beings for 70 turns is about $0.80 and a world that grows to 13 beings costs half as much again. Before you start, check that the turn your last check is on fits under the cap. If it does not, shorten the calendar. A trial that hits its cap just before the turn that matters is money spent for nothing.
- If a trial ends with "the model is not answering", the key or the balance is the problem. Stop and report it. The team adds credit at https://platform.openai.com/settings/organization/billing/
- Do not run `make story` or pass `--story`. Do not start full worlds (`make run`, `make run-villages`). Do not click "story" on the world page. Those cost money outside the budget.
- Never print the key in `code/terralingua/.env`.

## Several agents at once

Each trial runs on its own port with its own logs, so trials do not disturb each other. What makes it work:

- Different names. Take the name prefix you were given.
- Different lines of ideas, so two agents do not buy the same answer twice.
- No more than 4 trials running at the same time on one machine. More than that and the model starts refusing requests.
- Records are one file per trial in `trials/`. Never edit another trial's record. `docs/REUNION_TRIALS.md` is written by `make trials`, so do not edit it by hand, and leave it to whoever is collecting the round.
- Do not commit, push or delete anything. Leave the worlds in place. Report back with your trial names.

## What to report

For each trial: its name, the idea, how it ended and at what turn, the numbers on its last line, and its cost. Then one paragraph: what this line of ideas showed and what you would try next. If a trial succeeded, say so first.
