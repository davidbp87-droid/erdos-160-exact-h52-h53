#!/bin/sh
# Verify the Erdős #160 witnesses two ways and re-find them by local search.
set -e
python3 verify.py --selftest
python3 verify.py witness_N53_k6.txt
python3 verify2.py witness_N53_k6.txt
python3 verify.py witness_N70_k7.txt
python3 verify2.py witness_N70_k7.txt
gcc -O2 -o bls bls.c
./bls 52 6 120 21
python3 verify.py best_bls_N52_k6.txt
./bls 70 7 120 2
python3 verify.py best_bls_N70_k7.txt
