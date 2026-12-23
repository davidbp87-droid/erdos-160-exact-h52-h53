#!/usr/bin/env python3
"""Independent verifier for Erdos #160 colourings.
Usage: verify.py colouring.txt   (whitespace/comma separated colours, any labels)
Checks every 4-term AP in {1..N} has >=3 distinct colours. Exit 0 iff valid.
Also: verify.py --selftest  (controls: known small cases + planted bad colouring)
"""
import sys

def check(col):
    N = len(col)
    bad = []
    d = 1
    while 1 + 3 * d <= N:
        for a in range(N - 3 * d):
            ap = (col[a], col[a + d], col[a + 2 * d], col[a + 3 * d])
            if len(set(ap)) < 3:
                bad.append((a + 1, d, ap))
        d += 1
    return bad

def main():
    if sys.argv[1] == "--selftest":
        # N=4 needs 3 colours; 0,1,0,2 valid (AP 1,2,3,4 colours {0,1,2})
        assert check([0, 1, 0, 2]) == []
        # constant colouring invalid for N>=4
        assert check([0, 0, 0, 0]) != []
        # two-colour alternating invalid (AP 1..4 uses 2 colours)
        assert check([0, 1, 0, 1]) != []
        # N<=3 vacuous
        assert check([5, 5, 5]) == []
        print("selftest OK")
        return
    text = open(sys.argv[1]).read().replace(",", " ")
    col = [int(t) for t in text.split()]
    bad = check(col)
    print(f"N={len(col)} colours_used={len(set(col))} bad_APs={len(bad)}")
    if bad:
        print("first bad:", bad[:5])
        sys.exit(1)
    print("VALID")

if __name__ == "__main__":
    main()
