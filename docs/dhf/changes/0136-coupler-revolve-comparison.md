# Change 0136 — Coupler revolved-profile comparison

Issue #415. Independent diagnostic on S139 DEV `a4ba8459b17ab1061321df5b056b274dc8884da1`, CBPF `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Maintainer requested evaluating whether the stacked coaxial coupler features and patterned tapered bores can be faster as revolved profiles. Geometry-equivalent comparison only, not a physical redesign. Keep actual published models and references intact; do not merge this diagnostic.

## Ordered checkpoints

1. Baseline: select the existing ten plain models and the ten retained patterned standalone sources/contracts as internal qualifications (no additional public variants), plus the existing five display-frame cases. Full identical proof. Use the existing scheduling/verification configuration. Record the runner and per-case timings. The full S139 pin candidate 48840328234 is an earlier observation: Center plain 9.15 s, Edge plain 9.91 s, two patterned display assemblies 44.67 / 41.57 s, not a controlled baseline for this reduced scope.
2. Change only the rear reference bores: one positioned XY radial profile, one subtractive revolve about Y per seed, preserve straight and tapered blind section, rear depth and the existing four Center / three Edge / two Corner rectangular patterns, their count, pitch, lanes, reversal and handedness. Source contracts: S139 features.revolve, features.shape-rectangular-pattern and primitives2d.path; the positioned revolve test proves saved placement edits. Compare the same 25-case full scope and preserve original references and edit tolerances. Adjust only explicit expected command counts for replaced operations. Require one closed body per standalone part and exact geometry/reference equivalence. Retain the plain cases as unchanged negative controls.
3. Separately assess the three coaxial mounting Hole operations (front tube seat, screw passage, rear relief) and two stacked locator cylinders. Use exact stepped radial profiles, preserve different locator overlap for Center versus Edge/Corner. Do not mix with the tapered-hole experiment when comparing timing. Retain other cylinders, markings, lofts and placement.
4. Record measured per-case and phase durations, command counts, actual runner identity, complete reference/parameter verification and any errors. Claim a speedup only with sufficient comparable evidence. If further acceptance is justified, transfer only the winning construction to a fresh DEV-based change and independently qualify actual consumers. No new public API or framework.

## Status

Baseline selection adds ten retained patterned sources as internal qualifications only. Full 25-case comparison scope requested. No modeling source or expectations changed. Candidate comparison pending baseline.
