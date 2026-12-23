#!/usr/bin/env python3
"""Equality encoding for Erdős #160: one-hot x[i,c], e[i,j] = same colour.
Each 4-AP: at most one of its 6 pairwise equalities holds (equivalent to
>=3 distinct colours). Usage: encode3.py N k out.cnf"""
import sys
from itertools import combinations
N, k, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
def x(i, c): return i * k + c + 1            # i 0-based
e_id = {}
nxt = N * k + 1
for i, j in combinations(range(N), 2):
    e_id[(i, j)] = nxt; nxt += 1
clauses = []
for i in range(N):
    clauses.append([x(i, c) for c in range(k)])
    for a, b in combinations(range(k), 2):
        clauses.append([-x(i, a), -x(i, b)])
for (i, j), e in e_id.items():
    for c in range(k):
        clauses.append([-e, -x(i, c), x(j, c)])
        clauses.append([-e, x(i, c), -x(j, c)])
        clauses.append([-x(i, c), -x(j, c), e])
aps = [(a, a+d, a+2*d, a+3*d) for d in range(1, N) if 3*d < N for a in range(N-3*d)]
for ap in aps:
    es = [e_id[(min(p, q), max(p, q))] for p, q in combinations(ap, 2)]
    for e1, e2 in combinations(es, 2):
        clauses.append([-e1, -e2])
# symmetry: position 0 colour 0; first-occurrence
clauses.append([x(0, 0)])
for i in range(1, N):
    for c in range(1, k):
        clauses.append([-x(i, c)] + [x(j, c - 1) for j in range(i)])
with open(out, "w") as f:
    f.write(f"c erdos160 equality N={N} k={k} aps={len(aps)}\n")
    f.write(f"p cnf {nxt-1} {len(clauses)}\n")
    for cl in clauses:
        f.write(" ".join(map(str, cl)) + " 0\n")
print(f"N={N} k={k} vars={nxt-1} clauses={len(clauses)} aps={len(aps)}")
