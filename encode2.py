#!/usr/bin/env python3
"""Pattern encoding for Erdős #160: forbid every colour assignment to a
4-AP whose image has <=2 colours (clause length 4). Usage: encode2.py N k out.cnf [sym]
sym=1 adds first-occurrence symmetry breaking; sym=0 only x[1,0]."""
import sys
from itertools import combinations, product

N, k, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
sym = int(sys.argv[4]) if len(sys.argv) > 4 else 1
def v(i, c): return (i - 1) * k + c + 1
clauses = []
for i in range(1, N + 1):
    clauses.append([v(i, c) for c in range(k)])
    for a, b in combinations(range(k), 2):
        clauses.append([-v(i, a), -v(i, b)])
aps = [(a, a+d, a+2*d, a+3*d) for d in range(1, N) if 1+3*d <= N for a in range(1, N-3*d+1)]
patterns = [p for p in product(range(k), repeat=4) if len(set(p)) <= 2]
for ap in aps:
    for pat in patterns:
        clauses.append([-v(ap[j], pat[j]) for j in range(4)])
clauses.append([v(1, 0)])
if sym:
    for i in range(2, N + 1):
        for c in range(1, k):
            clauses.append([-v(i, c)] + [v(j, c - 1) for j in range(1, i)])
with open(out, "w") as f:
    f.write(f"c erdos160 pattern N={N} k={k} aps={len(aps)} sym={sym}\n")
    f.write(f"p cnf {N*k} {len(clauses)}\n")
    for cl in clauses:
        f.write(" ".join(map(str, cl)) + " 0\n")
print(f"N={N} k={k} vars={N*k} clauses={len(clauses)} aps={len(aps)} patterns={len(patterns)} sym={sym}")
