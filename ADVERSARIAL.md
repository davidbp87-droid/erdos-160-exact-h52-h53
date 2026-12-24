# Adversarial self-audit — Erdős #160 exact values (2026-12-23)

Claim attacked: h(70)≤7, extending the recorded bound h(N)≤7 for
N≤66, together with independent certificates for h(52)=h(53)=6
(already listed in OEIS A402186 since 14 November; see correction
note dated 2026-12-24, verdict VERIFIED ehxfw0, in README.md).

1. **Witness validity.** Both colourings are checked by two independent
   programs with different AP enumerations (by difference; by all
   quadruples with b−a=c−b=d−c). AP counts match the formula
   sum_{d} (N−3d): 442 at N=53, 782 at N=70. Negative controls
   (constant, alternating two-colour) are rejected; N≤3 vacuity tested.
   Colour labels are arbitrary; class sizes are printed in README.
2. **Exactness logic.** h(53)≤6 is the witness. h(53)≥6 uses prior
   certified h(36)=6 plus monotonicity (restriction of a colouring of
   {1..53} to {1..36}). We did not re-verify the prior DRAT
   certificates; exactness is conditional on that published record,
   which the README cites explicitly. Unconditionally we claim only
   the upper bounds h(53)≤6 and h(70)≤7.
3. **Off-by-one / convention.** h(N) is the least number of colours
   (erdosproblems.com convention). Erdős's original partition wording
   counts h(N)−1 for N≥4 (noted in the Oct 2026 write-up); we use the
   page's h throughout and say so. APs are nonconstant (d≥1); a
   constant "AP" a,a,a,a is not a four-term progression of distinct
   positions and is excluded in both checkers.
4. **Search reproducibility.** bls.c is deterministic given (N,k,seed)
   up to the wall-clock stopping rule; the reported seeds reach cost 0
   in 7,136 / 12,406 steps, far inside the time budget, so run.sh
   re-finds witnesses (possibly the same ones) on an unloaded machine.
   The shipped witness files are the certificate regardless.
5. **What failed, honestly.** N=54,k=6: BLS seed sweeps (best cost 1),
   LNS subproblems (UNSAT for fixed subsets, timeouts for larger free
   sets), kissat pattern/equality encodings (timeouts). No claim about
   h(54). Earlier SAT timeouts at N=52 were initially misread as
   evidence of UNSAT; BLS seed 21 then found a colouring — a reminder
   recorded here that timeouts are not evidence.
6. **Novelty.** December 2026 adjacent work (pfau3b 7-colour/79-position
   partial; subpolynomial upper-bound claims) is disclosed in README.
   A later search on 2026-12-23 found Davis's finite-bounds page using
   Scott Schluer's 6-colour word of length 53 (pair (6,53)), so
   h(53)≤6 was already available; novelty for h(52)=h(53)=6 is NOT
   claimed. Correction (2026-12-24, verdict VERIFIED ehxfw0): OEIS
   A402186 already lists h(52)=h(53)=6 since 14 November. The
   contribution to present is the colouring of 70 with 7 colours,
   i.e. h(70)≤7 (no 7-colour witness beyond 66 found); the
   6-colourings are independent certificates for already-listed
   values.
7. **Prize/completeness.** No prize attaches to #160 as far as the
   problem page/board show; growth of h(N) remains open. Finite
   partial only.

Residual risk: the prior exact table (lower bound h(36)=6) could in
principle be wrong, which would downgrade "exact" to "upper bound";
the witnesses themselves are elementary and checkable by hand-held
code in milliseconds. Independent no-verdict adversarial review still
needs commissioning (authoring subagent could not spawn a reviewer).
