# Minimum Spanning Tree Blitz Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/QLJolly/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/QLJolly/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast, exact minimum spanning tree solver for the
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on [make.fun](https://make.fun).

## What it does

`main.py` (Python 3.13, standard library only) reads one undirected weighted
graph from `/input/<id>.in` — first line `n m`, then `m` lines of `u v w`
(0-based vertices, weights `0 .. 2^62 - 1`) — and writes the exact total
weight of a minimum spanning tree to `/output/<id>.out`, or `-1` when the
graph is disconnected. A single vertex with no edges answers `0`. The
answer is written in full, even when it exceeds 2^63.

## Algorithm

Kruskal's algorithm: sort all edges by exact integer weight, then add an
edge whenever it joins two different components of an iterative union-find
(path halving + union by size). Loops are skipped, parallel edges and equal
weights are handled naturally, and the run stops as soon as `n - 1` tree
edges are taken. Input is parsed in bulk with `map(int, data.split())`.
Python integers keep every weight and the total exact — no floating point
anywhere.

## Performance

Timed end-to-end (interpreter startup included) on this machine:

| Case | Time |
| --- | --- |
| Max size: 50,000 vertices, 100,000 edges | ~0.32 s |
| Dense: 390 vertices, 77,865 edges | ~0.15 s |
| Long chain: 49,800 vertices, 59,000 edges | ~0.15 s |
| Disconnected large: 49,800 vertices, 59,000 edges | ~0.16 s |
| Many equal weights: 27,720 vertices, 87,120 edges | ~0.21 s |
| Practice example (17,600 vertices, 50,600 edges) | ~0.15 s |

All 7 public examples pass, 400/400 random small graphs match an
independent brute-force Prim implementation, and the large stress answers
were cross-checked against an independent heap-based Prim.

## Usage

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).

Built for make.fun — referral code `qjsvexkp`.
