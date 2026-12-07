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

Activation candidate 0d94f7a7, full native run 47834591538 passed all seven
cases including unchanged full Simple MFT, native 166.86 s / host 184.71 s.
Standalone length-only rail 28 saved edits, short direct case two, linked
corner three; original explicit-repeat cases retained (12 and two edits).
Original 250 mm STEP remains byte-identical; exact two additional cut regions
at Y212.5 and 237.5, 222.4104647545537 mm³ removed, no added material, no
unlisted regions. Both 150 mm linked rails similarly have two complete
additional cuts; original insert and intentional bracket delta unchanged.
Reconcile onto S116 Latch DEV cfd2b45c; requalify exact head and consumers.

## Accepted S121 independent folded rail reuse

#122 merged 8affd60e; permanent DEV regression 47893469192 passed. Both length-driven and historical explicit-repeat corner cases reuse the component-owned independent folded section/opening drawing, retaining world placement, linked occurrence identity, exact historical subset and added stations, bracket driver-clearance discrepancy, insert reference checks and edit/reopen assertions. Final complete DEV run 47894340275 passed all 64 cases; current corner 21.74 s native (three edits), explicit-repeat corner 18.50 s (two edits). No altered reference bytes or tolerances. Runner variation prevents controlled performance claims; active labor not measured.

## Obsolete diagnostic retirement

The actual linked length-driven corner verifies its three native length states, linked ownership, bracket fit, initially absent transverse cut after edit, edited reopen and the immutable original assembly reference including the approved geometry differences. Retire the obsolete explicit-repeat wrapper and its duplicate test data; the old geometry and its evidence remain in Git. Neither the accepted corner nor the full Simple MFT source changes. Focused full qualification 47912731207 passed all four cases; permanent impacted full 47913204158 passed all five cases. #131 merged a4d2952b.
