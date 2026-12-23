#!/usr/bin/env python3
"""Second independent checker for Erdős #160 colourings: enumerates all
quadruples a<b<c<d and tests the AP condition b-a=c-b=d-c directly.
Usage: verify2.py colouring.txt"""
import sys
from itertools import combinations
col = [int(t) for t in open(sys.argv[1]).read().replace(",", " ").split()]
N = len(col)
bad = 0
aps = 0
for a, b, c, d in combinations(range(N), 4):
    if b - a == c - b == d - c:
        aps += 1
        if len({col[a], col[b], col[c], col[d]}) < 3:
            bad += 1
            print("bad AP", a + 1, b + 1, c + 1, d + 1)
print(f"N={N} colours_used={len(set(col))} aps={aps} bad_APs={bad}")
print("VALID" if bad == 0 else "INVALID")
sys.exit(0 if bad == 0 else 1)
