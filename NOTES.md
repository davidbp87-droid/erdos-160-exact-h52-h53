# Erdős #160 — exact h(N) beyond 51 (front opened 2026-12-23)
Statement (erdosproblems.com/160, last edited 2025-12-02): h(N) = least k such that
{1..N} can be coloured with k colours so every 4-term AP contains >=3 distinct colours.
Estimate h(N). No prize seen on page/board. OEIS A402186.
Prior record (SciNet 2026-07-27; erdosproblemaday 2026-10-13): exact h(N) for N<=51
(3 on 4-12, 4 on 13-22, 5 on 23-35, 6 on 36-51; h=2 never), DRAT-verified jumps;
local-search witnesses h(N)<=7 up to N=66, no matching lower bounds.
Adjacent Dec-2026 work (disclose): VERIFIED submission pfau3b (~2026-12-21) 7 colours
on 79 positions, any <=564 of 1001 APs satisfiable, h(79) undecided; 10-12 Dec 2026
subpolynomial upper bound claims (itsdavis/solved-conjectures issues 1360/1904),
growth rate left open. Exact table beyond 51 not found extended (searches 2026-12-23).
Plan: 6-colour SAT witnesses for N>51 => h(N)=6 exactly (monotonicity + h(36)=6 prior).
If frontier N0 resists, bounded DRAT UNSAT attempt for 6 colours at N0 + 7-colour witness.
Outcome class: finite exact partial. Not complete, no prize.
Stop: per-instance nice timeouts; do not starve #64/#628; no UNSAT claim from timeout.
