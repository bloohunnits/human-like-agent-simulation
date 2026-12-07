# Settings a trial can change

Everything after `--` on the `scripts/trial.py` line goes to the world. A flag you give replaces the usual one.

## The usual settings

Without `--villages` (the busy world, `HOU_SIM_ARGS` in `code/__main__.py`):

```
--init_agents 10 --min_agents 2 --max_agents 20 --agent_lifespan 100 --reproduction_cost 50
--grid_size 30 --vision_radius 6 --food_zones [[8,8],[22,22]]
--init_food 100 --food_spawn_rate 1 --food-value 8 --stagger-ages 0.5
--scenario lineage --two_parent_spawn --memory-condition chained
```

With `--villages`, these go on top (`VILLAGE_SIM_ARGS`):

```
--scenario villages --init_agents 8 --max_agents 8 --agent_lifespan 400 --stagger-ages 0
--grid_size 48 --food_zones [[24,24]] --food_spawn_rate 2
```

Note `--max_agents 8` with 8 beings: no child can be born until someone dies. Raise it for any idea that needs children.

## Flags

| Flag | What it is | What we know |
| --- | --- | --- |
| `--init_agents N` | Beings at the start | 8 to 10. Cost grows with it |
| `--max_agents N` | No births past this many | Keep it at 20 or under, a baby boom runs up the bill |
| `--min_agents N` | The world adds a newcomer below this | Newcomers are strangers |
| `--agent_lifespan N` | Turns a being lives | 100 in busy worlds, 400 in villages. 300 on the busy world was never run |
| `--stagger-ages F` | First beings start with between (1-F) and all of their life left | 0.5 in busy worlds |
| `--reproduction_cost N` | Energy a child starts with. Each parent pays half | 50 |
| `--grid_size N` | The map is N by N and wraps around | 30 busy, 48 villages |
| `--vision_radius N` | How far a being sees | 6. At 3 on a big map nobody met |
| `--food_zones [[x,y],...]` | Where food grows (the villages move it themselves) | |
| `--food_spawn_rate N` | Pieces of food a turn, on average. Whole numbers only | 1 busy, 2 villages. A being burns 1 energy a turn |
| `--food-value N` | Energy in a piece | 8. At 5 the world starved |
| `--init_food N` | Energy of food on the map at the start | 100 |
| `--memory-condition NAME` | The memory formula | `chained` is the usual. `returning` is ours. The formula does not change returns with a past much, so leave it unless told |

## Scenario options

Pass them as one JSON value: `--scenario_options '{"together":8,"apart":24}'`.

For the villages (`code/hou_memory/villages.py`):

| Option | Usual | What it is |
| --- | --- | --- |
| `together` | 15 | Turns a gathering lasts |
| `apart` | 40 | Turns between gatherings. 22 or more, or nobody counts as returning |
| `first` | `"together"` | `"apart"` starts the world on the home grounds, so the first gathering comes after a stretch apart |
| `meeting_food` | `true` | `false`: nothing grows at a gathering |
| `harvest` | `[1,1]` | While apart, pieces the village in season gets for each piece the other gets. `[3,1]` is three to one. `[1,0]` gives the other village nothing. The season moves to the other village at each parting |
| `mixed_parents` | `false` | `true`: a child needs parents from different villages |
| `pairs` | `false` | `true`: a gathering is in fixed pairs, the first west being with the first east being and so on. Each pair is on its own ground at (8,10), (40,10), (8,38) or (40,38), out of sight of the other pairs and of both homes, with a stray of 3 there. A being whose partner died gets a new one at the next gathering, from those of the other village with no partner. A being left over stays home. 4 pairs at most |
| `weak_on_sight` | `false` | `true`: a being is also told "X looks weak from hunger" when X comes into its sight already weak, the first time or after more than 20 turns away. Without it a being is only announced at the moment it drops under `weak`, so a partner who weakened at home is never announced at the gathering |
| `hungry` | 20 | Under this energy a being is told it is weak from hunger. 0 for never |
| `stray` | 6 | A being farther than this from its ground is set back on it |
| `homes`, `meeting` | `[[24,10],[24,38]]`, `[24,24]` | The grounds. They are out of sight of each other on a 48 map |

For both the villages and the busy world (`code/hou_memory/lineage.py`):

| Option | Usual | What it is |
| --- | --- | --- |
| `ask_window` | 3 | Turns a partner has to ask back for a child |
| `old_age` | 20 | Turns of life left when a being is told only children carry on. 0 for never |
| `witness` | `true` | Beings in sight are told about gifts, thefts, births, deaths and hunger |
| `weak` | 10 | Energy under which others see a being as weak |

## Rough arithmetic for food

A being burns 1 energy a turn and starts with 50. A village of 4 with 2 pieces a turn worth 8 each could take in 16 a turn if it ate everything. Beings forage badly, so count on about half. While `harvest` is `[1,0]` the lean village takes in nothing: it loses `apart` energy before the gathering and `together` more during it if nothing grows there.
