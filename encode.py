#!/usr/bin/env python3
"""Encoder for Erdos #160: k-colouring of {1..N}, every 4-term AP >=3 colours.

One-hot x[i,c]. For each 4-AP and each colour pair {a,b}, forbid all four
positions using only {a,b}: clause OR_{p in AP} OR_{c notin {a,b}} x[p,c].
First-occurrence symmetry breaking (valid up to colour renaming).
Usage: encode.py N k out.cnf
"""
import sys
from itertools import combinations

def encode(N, k):
    def v(i, c):  # i in 1..N, c in 0..k-1
        return (i - 1) * k + c + 1
    clauses = []
    for i in range(1, N + 1):
        clauses.append([v(i, c) for c in range(k)])  # at least one
        for a, b in combinations(range(k), 2):
            clauses.append([-v(i, a), -v(i, b)])     # at most one
    aps = []
    d = 1
    while 1 + 3 * d <= N:
        for a in range(1, N - 3 * d + 1):
            aps.append((a, a + d, a + 2 * d, a + 3 * d))
        d += 1
    for ap in aps:
        for a, b in combinations(range(k), 2):
            clause = [v(p, c) for p in ap for c in range(k) if c != a and c != b]
            clauses.append(clause)
    # symmetry breaking: position 1 colour 0; colour c>0 first used only
    # after colour c-1 has been used
    clauses.append([v(1, 0)])
    for i in range(2, N + 1):
        for c in range(1, k):
            clauses.append([-v(i, c)] + [v(j, c - 1) for j in range(1, i)])
    return N * k, clauses, len(aps)

if __name__ == "__main__":
    N, k, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    nvars, clauses, naps = encode(N, k)
    with open(out, "w") as f:
        f.write(f"c erdos160 N={N} k={k} aps={naps}\n")
        f.write(f"p cnf {nvars} {len(clauses)}\n")
        for cl in clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")
    print(f"N={N} k={k} vars={nvars} clauses={len(clauses)} aps={naps}")
