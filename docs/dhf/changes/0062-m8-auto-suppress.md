# Change 0062 — Actual folded M8 rail automatic suppression

#305; reserved on DEV 7a9f6344f949c03861e6ef1dc1c1e6cb0d2cab8e; S128. Candidate adoption after consumer qualification.

The maintainer requests a tested 50 mm actual rail and the new automatic
pattern option. Existing explicit-switch model passes direct 50 mm and
native 50→100→50 (run 48332797472). S127 requires positive initial count:
a later zero suppresses the exclusive cut. This is an intentional
contract, not missing support for subsequent 50 mm native edits.

Evaluate count=max(0,...) and auto_suppress=True with no explicit
feature switch, on the actual folded component. Author the short-stock
entry at its valid 250 mm default, explicitly set 50 before save, then
reuse all 30 existing native edit tests, exact openings, folds, volume
and reopens. Do not silently enlarge inside the reusable component.
Maintainer clarification 2026-12-09: construct at dimensions that fit the
pattern initially, then edit the dimensions. Direct initial 50 mm construction
is not required. CBPF #803 was withdrawn; S127 remains unchanged.

Qualify the two actual consuming assemblies at their existing valid initial
sizes (corner rails 150 mm; MFT rails 1000/519 mm), including their existing
saved edits and independent placement, fit and geometry contracts. Check
linked rail edits through the zero threshold in the corner assembly. Keep
all independent references and tolerances unchanged. No pin, model-ID,
physical geometry, activation or publication change.

Accepted as step0035 via #306, DEV 619b93da. Final full 48339147302 passed all four cases and 37 edits; permanent gates 48340043984, 48340071108 and 48340054599 passed (no active model selection). See [review](../history/reviews/step0035-m8-auto-suppress.md).
