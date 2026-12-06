# Latch — bounded native-part diagnostics on S110

The complete latch remains parked. S110's sheet scope guard rejects native
sheet components, so no fused or static substitute assembly is allowed.
First isolate the pull bail (source features 33–41) using one native sheet
base, two physical pin openings in one sketch cut, and six native folds.

The full original eight-body STEP remains the independent reference.
The diagnostic compares the restored bail in its original rigid occurrence
pose with the uniquely located corresponding reference body. It does not
replace the full eight-body acceptance gate. The source pin hole diameter
edit is retained; sheet-rule edit parity remains separate.

Remaining physical parts: mounting foot (folds/flanges and later cuts),
operating handle (flipped sheet, two folds and locking opening), locking
spring (native curved contour flange and rivet hole), three rivets and
hinge pin. Full component occurrence ownership depends on upstream #413.
Do not activate the partial diagnostic or publish it as Latch.

## Pull bail — green first part

Run 47688263649, exact a4e9543b: native 4.12 s, host 18.20 s,
closed body 1315.1942882573012 mm³ in both candidate and original STEP,
36 faces/96 edges in both, maximum surface deviation 6.2133460719775205e-12
mm, zero area outside 0.05 mm, 0.25 mm spacing. Native hole diameter 4.1→4.3→4.1 and six folds passed.

## Operating handle — next diagnostic

Original 1.6 mm flipped sheet, six physical pivot holes, two native folds,
and late rectangular cut. Reuse the same model-local full-STEP comparison
in the original 180-degree occurrence pose. Qualify native K-factor edit
and restore. No full-latch acceptance or activation.

Combined run 47688558197 exposed two separate issues: the shared verification
helper omitted its pathlib import (local test defect), and S110's sheet
history guard rejects the post-fold single-profile cut before native execution.
Source inspection of `valid_sheet_history` / `_is_flat_sheet_cut` confirms only
a direct multi-profile cut of the original flat blank is supported. The locking
opening lies entirely in the fixed central web (Y±4.5 versus fold Y±5.75).
Move that exact rectangle into the existing physical flat-stock sketch cut;
this deliberately changes feature order, not design dimensions. Accept only if
the entire independently retained formed handle STEP comparison passes.
