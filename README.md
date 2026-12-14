# Maze Blitz 14 Dec B — A* with Manhattan heuristic

[![make.fun competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/gshop0164-commits/maze-blitz-14dec-b/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/gshop0164-commits/maze-blitz-14dec-b/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins".

`main.py` (Python 3.13, standard library only) reads the batch of mazes
from the only file in `/input` (or `MAKEFUN_INPUT_DIR`) and writes one
answer per maze to `/output` (or `MAKEFUN_OUTPUT_DIR`): the fewest
4-directional steps from `S` to `E`, or `-1` if unreachable.

Strategy: A* search guided by Manhattan distance, with the heap keyed
by `(f, -g)` so equal-`f` ties prefer the deeper node and open grids
do not fan out. The heuristic is split into per-row and per-column
distance arrays; g-scores live in a flat list.
