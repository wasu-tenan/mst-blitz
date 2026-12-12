# MST Blitz — fastest exact solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wasu-tenan/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wasu-tenan/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Reads the single graph in `/input/<id>.in` (first line `n m`, then `m`
lines of `u v w`, 0-based vertices, weights below 2^62) and writes one
line to `/output/<id>.out`: the exact total weight of a minimum
spanning tree, or `-1` when the graph is disconnected. A single vertex
answers `0`; loops and repeated edges are handled, and the total is an
exact Python integer, so answers past 2^63 print in full.

## How it is fast

Kruskal's algorithm with every bulk step pushed into C:

- Parsing is `list(map(int, data.split()))` — tokenising and integer
  conversion both run in C, exact at any weight.
- Each edge is packed into a single integer, `(w << 32) + (u << 16) + v`
  (vertices fit their 16-bit fields), so one `list.sort()` over plain
  ints orders the edges by weight — measurably faster than sorting
  `(w, u, v)` tuples, and the sweep unpacks with shifts and masks.
- The sweep is a single Python loop with inline path-halving
  union-find (union by rank in a `bytearray`), skipping loops, and it
  stops the moment the tree reaches `n - 1` edges instead of scanning
  the heavier tail.

Python 3.13, standard library only, no network.
