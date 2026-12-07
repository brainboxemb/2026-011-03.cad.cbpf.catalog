# MFT rail corner — S112 qualification candidate

Use the accepted owner-local rail, bracket and insert; no copied component geometry.
The original rail poses map local Y to world X/Y and local Z outward.
Rebase already-qualified bracket and insert from bottom-origin frames.
Check four actual solids, linked rail definition, original bores and material,
saved length edits and native reference parity for unchanged rail/insert bodies.
The bracket was intentionally changed by #28; verify the original missing
driver hole volume separately rather than weakening a full STEP equality gate.
Keep parked until actual native results and catalog pin #87.

## S114 limited production acceptance candidate

Run 47776675873 passed original-linked 150 mm rail occurrences, fit and
immutable historical STEP comparisons (existing approved bracket delta only).
Maintainer approved activation of the bounded explicit-repeat rail on
2026-12-07. It supports a minimum 100 mm rail; shorter and automatic partial
repeats remain in CBPF #175/#594. The existing corner geometry is unchanged.
Requalify the exact activated owners on the integrated S114 dev pin.

## S116 linked length-driven diagnostic

Independent internal case only. Reuse the new owner-local length-driven rail at 150 mm (3 round, 2 longitudinal, 1 transverse), keep the historical explicit-repeat case intact. Check exact two additional cut regions per rail, no added material, unchanged insert and already approved bracket clearance delta. One shared native rail definition, one automatic switch, edit/reopen at 85 mm (bracket fits; transverse absent), restore via 175 and 150. No change to public case pending qualification.

Linked run 47831063000 passed 85→175→150 mm, reopen with absent transverse
cut, both linked rail frames, six nominal openings, unchanged insert and
explicit source-derived two-cut delta per rail. Exact threshold follow-up
47832685653 also passed. Promote the qualified length-only example under the
same public ID, retain the previous explicit-repeat case internally with
its strict historical rail STEP comparisons. Qualification pending for
activation commit. Full Simple MFT independent definitions remain #620.
