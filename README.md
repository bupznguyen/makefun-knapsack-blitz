[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/bupznguyen/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/bupznguyen/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz: Fastest Solver Wins

Entry for the make.fun competition "0/1 Knapsack Blitz: Fastest Solver Wins"
($2 pot). `main.py` is an exact 0/1 knapsack solver: it reads a batch of cases
from `/input/<id>.in` and writes one maximum-value answer per case to
`/output/<id>.out`.

Per case it picks the cheapest exact method for the bounds the case meets:
all items fit (sum), DP over capacities, DP over values, or meet-in-the-middle
for n <= 30, with a Pareto-frontier DP as a safety net. Items heavier than the
capacity and value-0 items are filtered first; the whole input is parsed in
one fast pass.

## Run

```sh
python3 main.py
```

Python 3.13 standard library only. No network access. Deterministic:
identical input bytes always produce identical output bytes.
