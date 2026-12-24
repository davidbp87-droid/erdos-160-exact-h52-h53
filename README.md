# Erdős Problem #160 — h(70) ≤ 7 (7-colouring of {1,…,70}); h(52) = h(53) = 6 already in OEIS A402186

**Result (finite partial, not a solution of #160, no prize).**
Let $h(N)$ be the least $k$ such that $\{1,\dots,N\}$ can be coloured
with $k$ colours so that every four-term arithmetic progression contains
at least three distinct colours (Erdős Problem #160).

- **The contribution to present is $h(70)\le7$**: an explicit
  7-colouring of $\{1,\dots,70\}$, extending the previously recorded
  local-search upper bound $h(N)\le7$ for $N\le66$ to $N\le70$
  (no 7-colour word of length $>66$ was found in searches on
  2026-12-23).
- $h(52)=h(53)=6$ is **not new**: OEIS A402186 already lists
  $h(52)=h(53)=6$ (since 14 November). A December 2026 page (Davis,
  itsdavis.com, finite bounds for #160) likewise already uses a
  6-colour interval word of length 53 from Scott Schluer's data
  (palette/endpoint pair $(6,53)$). The 6-colourings in this
  repository are independent certificates reproducing those
  already-listed values, and no novelty is claimed for them.

> **Correction note (2026-12-24, verdict VERIFIED `ehxfw0`).** The
> colourings are correct. The novelty statement is corrected: OEIS
> A402186 already lists $h(52)=h(53)=6$ since 14 November, so those
> values are not presented as new. Ours to present is the colouring
> of 70 with 7 colours, i.e. $h(70)\le7$. The mathematics is
> unchanged.

The 6-colouring of $\{1,\dots,53\}$ (`witness_N53_k6.txt`, colours
0–5, class sizes 9,9,9,9,8,9):

```
1 4 2 5 1 0 5 4 3 4 0 3 0 2 1 5 4 0 5 3 3 2 5 1 4 3 4 2 2 1 0 1 2 0 5 5 3 0 2 4 1 4 3 3 5 1 2 5 1 3 0 2 0
```

Restriction to $\{1,\dots,52\}$ is the 6-colouring of 52. Combined with
the prior certified $h(36)=6$ (hence $h(N)\ge6$ for $N\ge36$ by
monotonicity), this gives $h(52)=h(53)=6$ exactly.
The 7-colouring of $\{1,\dots,70\}$ is in `witness_N70_k7.txt`.
Both witnesses are verified by two independent checkers (`verify.py`,
enumerating APs by difference; `verify2.py`, enumerating all quadruples
$a<b<c<d$ and testing $b-a=c-b=d-c$): 442 APs at $N=53$, 782 APs at
$N=70$, zero bad APs. Negative controls (constant colouring, two-colour
alternating) are rejected.

We did **not** determine $h(54)$: breakout local search over many seeds
and SAT attempts (pattern/equality encodings, kissat) found colourings
of $\{1,\dots,54\}$ with one bad AP but none with zero, and no UNSAT
certificate. So $h(54)\in\{6,7\}$ remains open here, as does the growth
of $h(N)$.

## Problem, prior record, December 2026 disclosure

Erdős #160 (erdosproblems.com/160, last edited 2025-12-02; Erdős–Freud;
OEIS A402186; no prize seen): estimate $h(N)$. Known bounds include
$h(N)\ll N^{1/4+o(1)}$ (Shi–Dong, arXiv:2607.20752, July 2026) and
$h(N)\gg\exp(c(\log N)^{1/9})$.

Prior exact table (SciNet record 2026-07-27; Erdős Problem a Day
2026-10-13): $h(N)=1$ for $N\le3$, $h(N)=2$ never, $h=3$ on 4–12,
$h=4$ on 13–22, $h=5$ on 23–35, $h=6$ on 36–51, with DRAT-verified
UNSAT certificates at the jumps and witness colourings throughout;
local-search witnesses gave $h(N)\le7$ up to $N=66$ without matching
lower bounds. An 18 October 2026 comment noted six colours almost
certainly hold at 52 but no proof/witness had been published.

**December 2026 adjacent work, disclosed:** a VERIFIED Erdős Problem a
Day submission (about 2026-12-21, `pfau3b`) shows every family of at
most 564 of the 1,001 four-term progressions in $\{1,\dots,79\}$ is
simultaneously 7-colourable, explicitly leaving $h(79)$ undecided;
10–12 December 2026 claims (itsdavis/solved-conjectures) give a
subpolynomial upper bound for $h(N)$, leaving the growth rate open.
Targeted searches on 2026-12-23 initially found no exact values beyond
$N=51$; a later search the same day found the Davis finite-bounds page
above, whose $(6,53)$ pair (Schluer's word) already implies
$h(52)=h(53)=6$ given the prior lower bound. As the correction note
above records, OEIS A402186 in fact already listed $h(52)=h(53)=6$
since 14 November. We correct the novelty claim accordingly: the
content to present here is the 7-colouring of $\{1,\dots,70\}$,
i.e. $h(70)\le7$; the 6-colourings of 52 and 53 are independent
certificates for already-listed values.

## Method

Witnesses were found by breakout local search (`bls.c`): weighted
bad-AP cost, best-move recolouring over all positions in bad APs, tabu,
weight increments at local optima, iterated perturbation of the best
colouring. Deterministic seeds: $N=52,k=6$ seed 21 reached cost 0 in
7,136 steps (the $N=53$ colouring is its extension by colour 0, found
by checking all six appendages); $N=70,k=7$ seed 2 reached cost 0 in
12,406 steps. SAT encodings (`encode.py` pair-clause, `encode2.py`
pattern, `encode3.py` equality) were validated against the known jumps
$h(13)=4$, $h(23)=5$ (UNSAT at $k=3,4$ respectively; SAT one below)
and used for unsuccessful $N=54$ attempts; no SAT result is claimed.
All runs were single-threaded and `nice`d on a shared machine.

## Reproduce

```sh
./run.sh   # verifies witnesses two ways; rebuilds bls and re-finds them
```

## Authorship and disclosure

Signed: **David Balsa <davidbp87@gmail.com>**.
This work was carried out by an AI agent (Muse Spark 1.3) at David
Balsa's direction, including the literature search, code, computation
and this text. David authorised the work and its publication but has
not personally checked the mathematics; it is not human peer reviewed.
An adversarial self-audit is in `ADVERSARIAL.md`; an independent
no-verdict adversarial review by a separate agent was not available to
the authoring subagent (depth limit) and remains to be commissioned.
