# Submission — Erdős Problem #160 (partial: exact h(52)=h(53)=6, h(70)≤7)

**Claim.** With h(N) the least number of colours colouring {1,…,N} so
every four-term arithmetic progression contains at least three distinct
colours: h(52)=h(53)=6, extending the certified exact table
(h(N)=6 for 36≤N≤51, SciNet 2026-07-27 / Erdős Problem a Day
2026-10-13) by two values; and h(70)≤7, extending the recorded
local-search bound h(N)≤7 for N≤66. Finite partial result only: the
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
claims; neither extends the exact table. Searches on 2026-12-23 found
no exact values beyond N=51 and no 7-colour witness beyond N=66.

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
