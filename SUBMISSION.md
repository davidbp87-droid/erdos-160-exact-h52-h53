# Submission — Erdős Problem #160 (partial: h(70)≤7; h(52)=h(53)=6 already in OEIS A402186)

**Claim.** With h(N) the least number of colours colouring {1,…,N} so
every four-term arithmetic progression contains at least three distinct
colours: the contribution to present is h(70)≤7, an explicit
7-colouring of {1,…,70} extending the recorded local-search bound
h(N)≤7 for N≤66. h(52)=h(53)=6 is not new: OEIS A402186 already
lists h(52)=h(53)=6 since 14 November (a 6-colour word of length 53
from Scott Schluer's data also already appears in Davis's December
2026 finite-bounds page, palette/endpoint pair (6,53)); the
6-colourings here are independent certificates reproducing those
already-listed values, with no novelty claimed for them. Finite
partial result only: the
growth of h(N) remains open, h(54)∈{6,7} is not determined here, and
no prize attaches to #160.

**Certificates.** Explicit colourings in the repository
(witness_N53_k6.txt, witness_N70_k7.txt), each verified by two
independent checkers enumerating all 4-term APs (442 APs at N=53,
782 at N=70, zero with <3 colours), with negative controls.
Exactness of h(52)=h(53)=6 combines the 6-colouring of {1,…,53} with
the prior certified h(36)=6 and monotonicity.

**Method.** Breakout local search (weighted bad-AP cost, best-move
recolouring, tabu, weight increments, iterated perturbation), fixed
seeds: N=52,k=6 seed 21 (cost 0 in 7,136 steps; N=53 by appending
colour 0); N=70,k=7 seed 2 (cost 0 in 12,406 steps). SAT encodings
validated on known jumps were used for unsuccessful N=54 attempts;
no SAT claim is made.

**Prior record / December disclosure.** Adjacent December 2026 work:
VERIFIED submission pfau3b (7 colours, any ≤564 of 1,001 APs in
{1,…,79}, h(79) undecided) and 10–12 Dec subpolynomial upper-bound
claims; neither extends the exact table. Searches on 2026-12-23 found no 7-colour witness beyond N=66; the
(6,53) word above was found in a later search the same day and is
credited here, as is the earlier OEIS A402186 listing of
h(52)=h(53)=6 (since 14 November) recorded in the correction note
below.

> **Correction note (2026-12-24, verdict VERIFIED `ehxfw0`).** The
> colourings are correct. The novelty statement is corrected: OEIS
> A402186 already lists h(52)=h(53)=6 since 14 November, so those
> values are not presented as new. Ours to present is the colouring
> of 70 with 7 colours, i.e. h(70)≤7. The mathematics is unchanged.

**Repository.** https://github.com/davidbp87-droid/erdos-160-exact-h52-h53
(witnesses, checkers, search code, README, adversarial self-audit,
reproduction script `./run.sh`).

**Authorship / AI disclosure.** Signed David Balsa
<davidbp87@gmail.com>. The work was carried out by an AI agent
(Muse Spark 1.3) at David Balsa's direction; he authorised it and its
publication but has not personally checked the mathematics. Not human
peer reviewed. An independent adversarial review without prior verdict
has not yet been commissioned (the authoring subagent could not spawn
a reviewer); a self-audit is in the repository.
