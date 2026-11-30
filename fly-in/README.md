*This project has been created as part of the 42 curriculum by deboiech.*

# Fly-in

## Description

Fly-in routes a fleet of drones from a start hub to an end hub through a network of zones, in as few simulation turns as possible.

Each map defines:
- the number of drones (`nb_drones`)
- the zones, with coordinates, an optional type and an optional `max_drones` capacity
- the connections between zones, with an optional `max_link_capacity`

Zone types:
- `normal`: 1 turn to enter
- `priority`: 1 turn, same as normal for now (not yet preferred when routing)
- `restricted`: 2 turns to enter. The drone spends one turn on the connection and arrives on the next turn
- `blocked`: never entered

## Instructions

Requires Python 3.10 or later. The project uses no external libraries.

Run a map:

```
make run MAP=maps/easy/02_simple_fork.txt
```

If `MAP` is not given, the easy linear map is used.

Other commands:

- `make debug MAP=...`: runs the map in Python's debugger (`pdb`).
- `make clean`: removes `__pycache__` and `.mypy_cache`.
- `make install`: installs `flake8` and `mypy`, needed only for linting.
- `make lint`: runs `flake8` and `mypy`. Both pass.
- `make lint-strict`: the same, with `mypy --strict`.

## Algorithm and implementation

- **Parsing** (`MapParser`, `Config`): reads the map line by line. Each line is checked as it is read, and an error stops the program with the line number and the cause. Checks include: the number of drones is positive, coordinates are whole numbers, zone types are valid, capacities are positive, connections point to zones that exist, there are no duplicate connections, and there is exactly one start and one end. Connections are stored in both directions. Capacities are kept in `Config.link_capacity`, keyed by a `frozenset` of the two zone names, so `a-b` and `b-a` share one entry.
- **Distance map** (`Pathfinder.mapping`): before the simulation starts, Dijkstra's algorithm runs once from the end zone. It gives each zone its cost to reach the end. Blocked zones are skipped. A min-heap (`heapq`) always gives the cheapest unprocessed zone.
- **Choosing a move** (`Movement.choose_next`): each drone looks at the zones next to it. It skips blocked zones, zones that are full, and connections that are full. Among the rest, it picks the zone with the lowest score, where the score is the zone's distance minus its own cost. A drone only moves if that score is lower than its current zone's score. Otherwise it waits.
- **Simulation** (`Movement.turn_move`): each turn, drones are handled in ID order. A drone that is crossing a restricted connection arrives first. Room is checked against current positions, so a drone that leaves a zone frees its space for later drones in the same turn.

Known limitations:
- Priority zones are not yet preferred.
- If no drone can move for 10 turns in a row, the program stops and reports a deadlock.

## Results

Turns to finish, compared with the targets from the subject:

| Map | Turns | Target |
|---|---|---|
| easy 01 linear path | 4 | ≤ 6 |
| easy 02 simple fork | 4 | ≤ 8 |
| easy 03 basic capacity | 4 | ≤ 6 |
| medium 01 dead end trap | 8 | ≤ 12 |
| medium 02 circular loop | 15 | ≤ 15 |
| medium 03 priority puzzle | 7 | ≤ 12 |
| hard 01 maze nightmare | 13 | ≤ 30 |
| hard 02 capacity hell | 16 | ≤ 35 |
| hard 03 ultimate challenge | 27 | ≤ 45 |

## Visualization

Output is one line per turn. Each move is `D<ID>-<zone>`, meaning that drone entered that zone. A drone starting a restricted connection is shown as `D<ID>-<from>-<to>`. Drones that don't move are left out of the line. When the program finishes, it prints `Finished in N turns`.

Example, from `maps/easy/02_simple_fork.txt`:

```
D1-junction D2-junction
D1-path_a D2-path_b D3-junction D4-junction
D1-goal D2-goal D3-path_a D4-path_b
D3-goal D4-goal
Finished in 4 turns
```

When the output is a terminal, it is coloured: drone IDs are cyan, and each zone name uses its colour from the map. After each turn, a line shows every zone with its occupancy (`n/capacity`, or just `n` for start and end) and a tag: `[R]` restricted, `[B]` blocked, `[P]` priority. Output piped to a file is plain text.

## Resources

- [Dijkstra's algorithm, Wikipedia](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm)
- [Python `heapq` documentation](https://docs.python.org/3/library/heapq.html)
- [Python `dataclasses` documentation](https://docs.python.org/3/library/dataclasses.html)
- [Python `enum` documentation](https://docs.python.org/3/library/enum.html)

### Use of AI

Claude (Anthropic) was used as a tutor and code assistant. It explained algorithms and Python concepts (Dijkstra's algorithm, `heapq`, `frozenset`, `enumerate`, Makefile variables). AI drafted this README, which I checked against the subject and the program output.
