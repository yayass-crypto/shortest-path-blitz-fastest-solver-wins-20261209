# Shortest Path Blitz — fastest exact Dijkstra solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yayass-crypto/shortest-path-blitz-fastest-solver-wins-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yayass-crypto/shortest-path-blitz-fastest-solver-wins-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
competition on make.fun — the fastest exact single-source shortest path
solver for large sparse directed graphs with non-negative integer weights.

`main.py` (Python 3.13, standard library only) reads one case from the
single `*.in` file in `/input` and writes one answer per query to the
matching `*.out` file in `/output`. With no input file present it reads
stdin and writes stdout instead, so the listing's sample check works too.

## Method

- **One Dijkstra per distinct source.** Queries are grouped by source (and
  by target within a source, so repeated `(s, t)` pairs are answered once);
  each source is searched exactly once.
- **Packed-integer heap.** Heap entries are a single int,
  `(dist << 15) | node` (N ≤ 25,000 < 2¹⁵), so pushes and pops compare
  plain ints instead of tuples. Distances stay exact Python ints — answers
  can pass 2⁵³, so no floats anywhere.
- **Stamp arrays, no per-source clearing.** `dist`/`seen` plus a per-source
  mark replace a fresh dist list per source, which matters on cases with
  hundreds of sources.
- **Early exit.** A source's search stops the moment every target asked
  from it is settled; `s == t` answers 0 on the first pop.
- **Fast parsing.** All integers are parsed at once with
  `map(int, data.split())`; the adjacency is a list of lists of
  `(to, weight)` tuples, whose inner loop benchmarks ~40% faster than
  indexed CSR arrays.

Local timings (this machine, best of runs): the 4 public examples are all
correct, with the practice test (13,003 nodes, 27,207 edges, 10,000 queries
from 3 sources) taking ~73–86 ms. Correctness was checked against a plain
reference Dijkstra on 300 random small graphs (self-loops, parallel edges,
zero weights, unreachable pairs): 300/300 match; plus spot-checks on
synthetic hidden-shape cases up to 25,000 nodes / 60,000 edges / 50,000
queries.

Deterministic: two runs write byte-identical output. No network, no clock,
no randomness.
