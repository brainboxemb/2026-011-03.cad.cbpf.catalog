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

Combined full run [47688722173](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47688722173) on f19305a37c518524e828b4276e19201d181e0513 passed both parts. Native 5.16 s, host 31.56 s, two workers/four sessions. Operating handle: volume 2511.063687052039 mm³ versus 2511.0636870520393 mm³ in original STEP; 32 faces/80 edges on both; max deviation 9.133497607689709e-13 mm, zero area outside 0.05 mm, spacing 0.25 mm. Original six pivot openings and fixed-web rectangle are all physical geometry; one native flat-stock cut, two folds, K-factor 0.40→0.39→0.40 passed. Pull bail repeated its full original STEP match (max 6.2133460719775205e-12 mm) and native diameter edits.

Two of four sheet parts are independently qualified. Mounting foot's post-fold hinge-tab trimming/bore and late seat cuts, and the spring's contour-flange rivet hole require additional sheet-history scope. Full native component/occurrence ownership remains blocked by CBPF #413. Do not extrapolate the standalone geometry proof into full latch acceptance.

## Manufacturing order and turned parts

Maintainer decision 2026-12-06: restore generic SCPF post-form cut capability
in CBPF, but author these parts in physical fabrication order wherever the
original reference can be preserved: cut the flat blank, then form it.
The handle already demonstrates this. For the mounting foot derive the
front-tab flat contour and bore locations by inverse development; the
original underside Ø4 mm seat is only 0.4 mm deep, not a through-hole.
Do not replace it by a through-cut or silently omit it. The spring's rivet
hole lies in its fixed straight mounting leg and should be made before forming.

Qualify the four turned parts independently with the original closed STEP
body in original world pose. The pin preserves its two source dimensions;
the fixed revolved rivets use one diagnostic shank-diameter parameter each
solely for the existing saved-edit comparison contract. No public new latch
configuration is implied. Full assembly remains parked.
