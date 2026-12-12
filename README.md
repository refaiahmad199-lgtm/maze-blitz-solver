# Maze Blitz — Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/refaiahmad199-lgtm/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/refaiahmad199-lgtm/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Batch solver for up to 64 mazes (each up to 120×120): prints the minimum
number of 4-directional steps from `S` to `E` for every maze, or `-1`
when the exit is unreachable.

## Algorithm

- The whole input is read as bytes and tokenised with one C-level
  `bytes.split()`, so parsing costs almost nothing.
- Each maze is flattened into a `bytearray` grid padded with a `#`
  border. The padding removes every boundary check from the inner loop:
  the neighbours of cell `x` are always `x-1`, `x+1`, `x-w`, `x+w`.
- A **bidirectional BFS** runs from both `S` and `E`, always expanding
  the smaller frontier one level at a time. On open mazes this searches
  roughly half the cells of one-way BFS, and when one endpoint sits in
  a small sealed pocket the search ends as soon as that pocket is
  exhausted instead of flooding the whole map.
- Distances live in flat Python lists indexed by cell, the four
  neighbour checks are unrolled, and the search stops as soon as the
  best contact between the two visited regions cannot be beaten (any
  undiscovered path must cross between the unexpanded frontiers, so it
  is at least `depth_s + depth_e + 1` long) — guaranteeing the exact
  shortest path with no wasted levels.

## Run

The solver reads the single file `/input/<id>.in` and writes
`/output/<id>.out` (mode `0644`):

```bash
python3 main.py
```

For local testing, when `/input` is empty it falls back to stdin/stdout:

```bash
printf '2\n4 5\nS.#..\n..#..\n.#..E\n.....\n3 3\nS#E\n###\n...\n' | python3 main.py
# 8
# -1
```
