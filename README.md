# Erdős #576 — ex(20; Q₃) ≥ 83

`ex(n; Q₃)` is the maximum number of edges in a simple graph on `n`
vertices containing no subgraph isomorphic to the 3-dimensional cube
graph `Q₃` (8 vertices, 12 edges). Erdős #576 asks for the behaviour
of `ex(n; Q_k)`; the order of growth is open even for `k = 3`.

## Claim

**ex(20; Q₃) ≥ 83**, by the explicit graph in `verify_erdos576.py`:
20 vertices, 83 edges, degree sequence 7⁸ 9¹⁰ 10², no copy of `Q₃`,
and maximal with that property (adding any non-edge creates a `Q₃`).

Previously located values: OEIS A402951 lists exact values through
`n = 19`, ending `…, 60, 65, 71, 76` for `n = 16, 17, 18, 19`
(accessed 2026-12-24). No value or lower bound for `n = 20` was
located on the erdosproblemaday.com problem page, in OEIS A402951, or
in web search on 2026-12-24 (the site's verified submission 1utu5k
covers exact values `n = 8..11` and lower bounds for `n = 12..15`,
all already in or below the OEIS table). No claim of absolute
bibliographic novelty.

Consistency check: deleting a minimum-degree (degree 7) vertex of the
construction leaves a `Q₃`-free graph on 19 vertices with 76 edges,
matching the published exact value `ex(19; Q₃) = 76`.

## How it was found

Simulated annealing / local search over graphs on 20 vertices,
minimising `λ·(#copies of Q₃) − #edges` with adaptive `λ`, exact
incremental copy counts, greedy maximal completion, and restarts from
the best feasible graph found. As a positive control, the same search
reproduced a 76-edge `Q₃`-free graph on 19 vertices, matching the
published optimum. The construction above is the best feasible graph
found; the search itself is not part of the proof.

## Verification

```
python3 verify_erdos576.py
```

Standard library only, well under a minute. It checks symmetry and
the edge count, counts `Q₃` embeddings exactly from the definition
(must be 0), runs a positive control (the cube itself is detected,
embedding count 48), a sensitivity/maximality check (every non-edge
creates a `Q₃`), and the 19-vertex consistency check above. Ends
with PASS/FAIL.

## Scope

A finite lower bound for one value of `n` only. It does not determine
`ex(20; Q₃)` exactly and says nothing about the asymptotic order of
`ex(n; Q₃)`, which remains open.

## Prior work

The same bound, 83 edges on 20 vertices, has been public since 24 November 2026 in HaogeBob/erdos576-cube. Credit for priority goes there; this repository is an independent confirmation.

License: MIT.
