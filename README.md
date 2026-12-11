# Minimum Spanning Tree Blitz — Fastest Solver

[![Competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/isyaweb-a11y/mst-blitz-1211/rank.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/isyaweb-a11y/mst-blitz-1211/reward.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver for the make.fun bounty
"Minimum Spanning Tree Blitz: Fastest Solver Wins"
(`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`).

## How it works

`main.py` (Python 3.13, standard library only) reads the graph from
`/input/<id>.in` and writes the MST total weight — or `-1` when the graph
is not connected — to `/output/<id>.out`.

Algorithm: **Kruskal with union-find**, tuned for speed since the bounty
is scored on correctness *and* fastest CPU time:

- **Fast parsing:** the whole file is read as bytes and converted with
  `list(map(int, data.split()))` — the split and the integer conversion
  both run in C.
- **Fast edge build/sort:** edges are built as `(weight, u, v)` tuples
  with C-level slicing and `zip`, then sorted with the C `list.sort`.
  Exact Python integers throughout, so weights up to 2^62 − 1 and totals
  past 2^63 are exact (no floats anywhere).
- **Inline union-find:** find with path halving is inlined in the
  Kruskal scan (no function call per edge), union by size, early exit
  as soon as `n − 1` edges are taken. Loops (`u == v`) are skipped.
- **Fast paths:** a single vertex answers `0` immediately; fewer than
  `n − 1` edges answers `-1` without sorting.

## Verification

- Public examples: **7/7 match** (including the 17,600-vertex practice test).
- Fuzzed against an independent Prim (heap) reference implementation:
  **400 random cases, 0 mismatches** (loops, duplicate edges, weights 0,
  1–3, near 2^62, disconnected graphs, `n = 1`).
- Benchmarks on max-size synthetic inputs (this shared VM; wall times
  inflated, CPU is the graded metric): practice test ≈ 0.15 s CPU,
  50,000 vertices / 100,000 edges ≈ 0.17 s CPU — well inside the
  1.05–1.28 s hidden-test caps.
