# 0/1 Knapsack Blitz: Fastest Solver

[![Competition](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/albertbuilds123-hub/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/albertbuilds123-hub/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An entry for the [0/1 Knapsack Blitz: Fastest Solver](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty on [make.fun](https://make.fun/r/t6bk768d) — $2, 3 paid places.

`main.py` (Python 3.13, standard library only) is an exact 0/1 knapsack solver. It reads the batch of cases from `/input/<id>.in` and writes one answer per case to `/output/<id>.out` — file I/O, not standard input and output, as the rules require.

The solver picks its method per case from the bounds the case meets: every usable item fits, take them all; n ≤ 30, meet in the middle; n·W small, a DP over capacities; n·total-value small, a DP over values; otherwise a Pareto frontier of non-dominated (weight, value) pairs. A DP over capacities alone would run out of memory or time on the very large W cases, and a DP over values alone on the large-value ones, so the dispatch is what makes every hidden test answerable.

Verified locally: all 4 public kit examples byte-identical, and 0 mismatches on 200 random small cases checked against brute force. The practice example (20 cases, N 80–120, W 500–800) runs in well under its 1.6 s cap, and the largest DP cases stay near the 1.2 M-cell scale the rules describe.

## Usage

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```
