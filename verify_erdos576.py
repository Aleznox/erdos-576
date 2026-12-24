#!/usr/bin/env python3
"""Verify: ex(20; Q3) >= 83 for Erdos problem #576.

Q3 is the 3-dimensional cube graph (8 vertices, 12 edges, 3-regular
bipartite). ex(n; Q3) is the maximum number of edges in an n-vertex
simple graph containing no subgraph isomorphic to Q3.

The graph below has 20 vertices and 83 edges. This script checks, from
the definitions and with the standard library only:
  1. the adjacency list is symmetric, loopless, 20 vertices, 83 edges;
  2. it contains no copy of Q3 (exact embedding count, must be 0);
  3. positive control: the cube graph Q3 itself is detected (count > 0);
  4. sensitivity: adding any single non-edge creates a copy of Q3
     (the graph is maximal Q3-free), so the detector is not vacuous;
  5. consistency: deleting a minimum-degree vertex leaves a Q3-free
     graph on 19 vertices with 76 edges, matching the published exact
     value ex(19; Q3) = 76 (OEIS A402951).
Ends with PASS/FAIL.
"""
import itertools
import sys

ADJ = {
    0: [3, 6, 7, 9, 11, 13, 14, 17, 19],
    1: [2, 3, 8, 10, 11, 14, 16],
    2: [1, 4, 5, 8, 10, 12, 15, 16, 18],
    3: [0, 1, 6, 7, 8, 10, 11, 13, 14, 19],
    4: [2, 6, 12, 14, 15, 18, 19],
    5: [2, 7, 9, 10, 12, 13, 15, 16, 17],
    6: [0, 3, 4, 9, 11, 14, 17, 18, 19],
    7: [0, 3, 5, 10, 12, 13, 19],
    8: [1, 2, 3, 10, 11, 14, 16],
    9: [0, 5, 6, 11, 15, 16, 17],
    10: [1, 2, 3, 5, 7, 8, 12, 13, 15, 16],
    11: [0, 1, 3, 6, 8, 9, 14, 17, 19],
    12: [2, 4, 5, 7, 10, 13, 15, 16, 18],
    13: [0, 3, 5, 7, 10, 12, 19],
    14: [0, 1, 3, 4, 6, 8, 11, 18, 19],
    15: [2, 4, 5, 9, 10, 12, 16, 17, 18],
    16: [1, 2, 5, 8, 9, 10, 12, 15, 17],
    17: [0, 5, 6, 9, 11, 15, 16],
    18: [2, 4, 6, 12, 14, 15, 19],
    19: [0, 3, 4, 6, 7, 11, 13, 14, 18],
}


def count_q3(adj):
    """Count embeddings of Q3. Fix a vertex x as cube corner 000 and an
    ordered triple (a, b, c) of distinct neighbours as 001, 010, 100.
    Then 011 must be a common neighbour of a, b; 101 of a, c; 110 of
    b, c; and 111 a common neighbour of those three, all eight
    vertices distinct. Each copy of Q3 is counted 8 * 6 = 48 times."""
    nbr = {v: set(ns) for v, ns in adj.items()}
    total = 0
    for x, ns in nbr.items():
        for a, b, c in itertools.permutations(sorted(ns), 3):
            base = {x, a, b, c}
            for ab in (nbr[a] & nbr[b]) - base:
                for ac in (nbr[a] & nbr[c]) - base - {ab}:
                    for bc in (nbr[b] & nbr[c]) - base - {ab, ac}:
                        w = (nbr[ab] & nbr[ac] & nbr[bc]) - base - {ab, ac, bc}
                        total += len(w)
    return total


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(("ok  " if cond else "FAIL"), name)
        ok = ok and cond

    verts = sorted(ADJ)
    check("20 vertices labelled 0..19", verts == list(range(20)))
    check("no loops", all(v not in ADJ[v] for v in verts))
    check("adjacency symmetric",
          all(v in ADJ[u] for v in verts for u in ADJ[v]))
    edges = sum(len(ADJ[v]) for v in verts) // 2
    check(f"83 edges (got {edges})", edges == 83)
    degs = sorted(len(ADJ[v]) for v in verts)
    print("degree sequence:", degs)

    copies = count_q3(ADJ)
    check(f"no copy of Q3 (embedding count {copies})", copies == 0)

    # Positive control: Q3 itself must be detected.
    cube = {v: [v ^ (1 << i) for i in range(3)] for v in range(8)}
    c = count_q3(cube)
    check(f"positive control: Q3 detected (count {c} = 48)", c == 48)

    # Sensitivity / maximality: every non-edge, if added, creates a Q3.
    bad = []
    for u, v in itertools.combinations(verts, 2):
        if v not in ADJ[u]:
            adj2 = {k: list(ns) for k, ns in ADJ.items()}
            adj2[u].append(v)
            adj2[v].append(u)
            if count_q3(adj2) == 0:
                bad.append((u, v))
    check(f"maximal: every non-edge creates a Q3 "
          f"({len(bad)} exceptions)", not bad)

    # Consistency with the published exact value ex(19; Q3) = 76.
    vmin = min(verts, key=lambda v: len(ADJ[v]))
    sub = {v: [u for u in ADJ[v] if u != vmin]
           for v in verts if v != vmin}
    e19 = sum(len(ns) for ns in sub.values()) // 2
    check(f"delete min-degree vertex {vmin}: 19 vertices, "
          f"{e19} edges, Q3-free", e19 == 76 and count_q3(sub) == 0)

    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
