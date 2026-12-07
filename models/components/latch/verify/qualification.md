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

## Six complete physical parts; source-flat audit

Full CI [47690981103](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47690981103) at 6eda0464 qualified six independent parts. Native 7.43 s, host 24.63 s; three workers, six sessions. Original STEP matches for both bail rivets (68.306968388595 mm³ each; max deviations 3.6621e-15 / 3.7682e-15 mm), hinge pin (191.665426202860 mm³; 1.0987e-14 mm), locking rivet (29.322055032280 mm³; 5.7732e-15 mm), plus previously green bail and handle. All ten new saved edit/restores passed. The rivet diagnostic shank parameters are not new product settings.

Read-only native source audit [47691260801](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47691260801) at 881116e9 reopened a temporary byte-identical copy of original latch.sc blob 2abc16a6 in SolidCraft 0.54.1. Eight closed source bodies; the six accepted part volumes agree with the historical production STEP. All four sheet flat patterns returned. The temporary audit was removed from the recurring bail check after retaining this evidence.

Mounting foot: original four 90° bends, R0.6, K0.40, 2 mm sheet; bend allowance 2.199114857512855 mm. Flat through-holes: (38.5,0)/(52.5,0) Ø4.2, (45.5,0) Ø3.2, (45.5,±15.299114858) Ø4.1, (20.5,±10.699114858) Ø3.9. The original source reports a bottom pocket at (45.5,0), outer R2, inner R1.6, z=0→0.4 mm. Source developed outline includes the asymmetric front-tab taper/relief (x25.5→25.904494382→28.904494382) and R3.5 front lobes. Retain the actual lines/arcs, not sampled polygon. Independent blank area 979.9776772595618 mm²; four-bend correction 26.643529605936163 mm³; predicted volume before seat 1814.502438561411 mm³. Full original source volume 1812.6928812335018 mm³. The missing annular seat removes 1.809557368467721 mm³. Candidate uses exact flat contour, seven holes in one cut, four folds. A verification-only seat cut isolates this remaining API gap, never included as a model workaround or considered a complete native consumer. Full STEP comparison after this diagnostic is mandatory; the candidate remains parked.

Locking spring: native source flat length 34.62964534 mm, width 8.4 mm, thickness 0.7 mm, K0.42, Ø3.2 hole at (2.5,-4.2) relative to flat start. The native source reports two **rolls** (90° R0.8, 262° R1.0; developed roll widths 1.8064157758141306 and 6.173229564303952 mm). This resolves the earlier assumption that two ordinary bends would suffice: the exact source uses contour-flange roll geometry and the native flat development uses mid-thickness for these rolls. Do not substitute a generic K-factor fold calculation (34.285606 mm) or split a 262° curl into arbitrary short folds. Preserve the manufacturing-first intent and ask for an actual supported pre-punched contour/curl capability if needed. Generic post-form cuts remain a separate SCPF parity obligation. S112 upstream #580 targets reusable sheet ownership only.

## Fabrication-first mounting foot result

Full [47691597209](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47691597209), exact 08f342b5dd34d0aa5854d42955ca10f211bb7c4c, passed seven diagnostic cases on S110. Native 9.35 s, host 23.78 s, three workers/six sessions. The developed mounting foot before seat measured 1814.5024386017744 mm³ with exact 43 × 21.7 × 11.5 mm envelope. Four folds and seven native flat-stock holes, saved mounting diameter 4.2→4.4→4.2, and measured flat cutout centers passed. The verification-only Ø4 × 0.4 mm seat removed 1.8095573684668 mm³; resulting volume 1812.6928812333076 versus historical 1812.692881233503 mm³, 65 faces/155 edges on both, max sampled surface deviation 0.00789820986651658 mm with zero area beyond the unchanged 0.05 mm tolerance, spacing 0.25 mm. This confirms physical equivalence of the pre-cut/four-fold sequence apart from the precisely isolated shallow seat, which is not yet a CBPF authored feature. Do not mark the mounting foot as a fully qualified model. No reference changes.

## Locking spring — native contour roll diagnostic

Use the existing public open-chain contour-flange API for the exact four
source segments: two straight legs and tangent arcs (90° and 262°). The
original contour coordinates and rule are retained; only width is exposed
for this saved-edit verification. Independent mid-surface developed length
34.62964534011808 mm; unpunched volume 203.6223145998943 mm³. The pre-punch Ø3.2 is
on the straight mounting leg, 2.5 mm from the flat start. S110 lacks a
public native pre-punch on this contour-roll receiver; the comparison-only
hole operation isolates that missing cut, not an accepted model workaround.
Check the actual roll table, width edits and full historical STEP match.
Do not replace native rolls by approximate solids or segmented folds.

First run 47692221186 failed on the authored-local bbox expectation, not the native roll geometry. CBPF's right-handed XZ plane yields the source contour at negative Y/Z; observed unpunched volume 203.62231459920173 mm³ and local bbox [43,-8.4,-18]→[58.35,0,-2]. This is a rigid 180° rotation about X relative to the historical source occurrence. Keep that local frame explicit, compare in original occurrence pose, and place the diagnostic hole at its corresponding local position. No volume or surface tolerance change.

Full [47692364317](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47692364317), exact 3a96590f94b1b40dd75cf89feac06c1ad7aece0a, passed all eight diagnostic cases (native 9.93 s, host 27.16 s; three workers/six sessions). Native contour has both exact rolls and correct flat length, width 8.4→9.4→8.4 saved edits, and source material. Unpunched 203.62231459920173 mm³; verification-only mounting-hole cut yields 197.992580563969 versus original 197.9925805639697 mm³; 13 faces/32 edges on each, sampled max deviation 0.0075281482866337394 mm, zero area outside unchanged 0.05 mm tolerance, 0.25 mm spacing. Six fully authored parts, two incomplete models with isolated verification-only cuts. No full-latch assembly or published product acceptance. Correctness requires actual authored native cut features and component occurrence support; S112 alone addresses only the latter.

## S112 component-owned part qualification

The accepted S112 pin is now on dev. Move the eight existing geometry definitions into one local LatchParts.py; existing internal qualification entrypoints now instantiate the individual native components and apply the material separately. Require one actual component.create for every part. The two missing standard hole operations remain explicitly unimplemented; no partial Latch product or substitute assembly is published. Preserve all original reference identities, design assertions and tolerances.

Full [47695547088](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47695547088) at 6b216bd13157b488b203369cd2e98e6cbc8c981c passed all eight reusable component qualification cases on S112: one actual native component creation per case, same original reference comparisons, saved edits and sheet histories. Native 11.52 s, host 25.22 s, three workers/six sessions. The six complete parts are fully authored; the foot counterbore and spring hole are still verification-only. No complete Latch assembly has been qualified. Continue with the ordinary hole operations on the accepted S113 successor; no partial product activation.

## S114 consumer candidate

S113 ordinary sheet drilling is included in accepted S114 b22cb6db. Replace the verification-only cuts with a real underside CounterboreHole before folding and an ordinary Hole on the contour flange's straight leg, centered on width. Preserve independent STEP, original envelope and all edit checks. The pocket and hole volumes follow the earlier independent source audit. The contour operation necessarily creates the rolls before the hole in native history; no flat-to-roll API is asserted. Full eight-part qualification pending; no assembly acceptance yet.

## S114 authored parts and assembly candidate

Run [47776457955](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47776457955) at 8a981d0e passed all eight real native parts, including the authored underside counterbore and spring hole. Native 8.119 s, host 27.968 s. Foot volume 1812.692881233307 mm³, max original STEP deviation 0.010020307593665104 mm. Spring volume 197.992580563969 mm³, max deviation 0.006326048165027895 mm. The prior focused run failed only because the verifier queried the non-summary pocket schema; use the qualified summary query. No geometry tolerance or reference changes.

The complete Latch candidate now instantiates the same eight independently checked components at the original SCPF rigid transforms. The eight-body reference contract derives world bounds from those independently qualified local dimensions and exact source placements; require full immutable STEP comparison and ownership/reopen evidence. The no-interference expectation is a diagnostic hypothesis, not established until measured against the original reference. If source contacts exist, investigate the independent source before changing any expectation. Keep process:false until acceptance; no joint/motion claim.

Full [47776947719](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47776947719) on fb60bd85 passed the complete source-pose assembly and all eight model-local part cases. Eight closed bodies, eight unique physical definitions/occurrences, no interference, all eight independently matched production STEP bodies; max deviation 0.010020307593665104 mm, within unchanged 0.05 mm tolerance. Native 24.112 s, host 40.609 s. Activate the original canonical owner only, after exact activation qualification; the independent part cases remain internal. No joint or motion claim. Reconcile accepted S114 pin-only merge #90 before integration.

## Functional grouping candidate (2026-12-07)

Maintainer approved one reusable Latch with three functional groups. Retain all eight independently verified bodies, material assignments, sheet/revolve history, placements, original reference and tolerances. Base owns foot, spring and its rivet; Handle owns handle and hinge pin; Bail owns bail and both pivot rivets. Pin allocation is a rigid-group modeling convention, not a claim about a qualified joint. Individual part wrappers remain diagnostic-only. S114's _validate_sheet_owner and plan_model in translators/shape.py currently require exactly one unshifted linear sheet per owner, so this draft is a deliberate consumer witness, not eligible to merge until genuine native mixed/multiple-sheet roots and final rigid sheet placement qualify.

## S116 actual linked nested reuse

Grouped Latch accepted in #99 at cfd2b45c with full 59-case qualification
47832354070 (499.65 s native / 517.59 s host), permanent build 47834744431.
Independent linked case #104 exercises two instances of the actual Latch at
X=0/100, 16 physical bodies and six group placements, using independent
original body geometry/frames/materials. First run 47835663351 passed native
geometry, ownership, interference and saved/reopened assembly verification:
Latch definition id 3, occurrence ids 4/55; child ids 6/25/34 shared through
both parent paths. The subsequent focused sidecar failed because that local
verifier assumes one body per labelled placement and requires at least one
native parameter edit. Latch is intentionally a fixed bought-in assembly;
do not invent editable inputs or body labels to satisfy an edit-only harness.
Keep the static assembly/reopen contract; the independent eight part cases
continue to check the four sheet histories and original STEP. Direct grouped
flat-pattern observation in the linked context was not executed, and is not
claimed as passed. The failed sidecar is retained in #104 history.

## S119 source layout consolidation

Move all geometry into Latch.py; keep part parameter/edit/STEP witnesses as
private qualification roots and move their existing contracts without changing
case IDs, geometry or tolerance. No new production parameters. All ten latch
cases require native qualification.

Add generic body-owned flat-pattern expectations to the assembly observation
that already identifies each body by independent geometry and occurrence path.
Query both linked occurrences of all four sheet parts before save/reopen and
on the reopened native document. No model-specific runtime hook or fake edits.
Retain all eight standalone edit and STEP witnesses unchanged in scope.

Run 47861475443: 202 build tests and 32 Pages tests passed. Standalone grouped
Latch and its STEP check passed; the linked case failed because native
sheet.flat_pattern rejects an occurrence-qualified proxy. Native component.list
and assembly.mass_properties identify the same four sheet definition bodies
through both placement paths. Verify those definitions once per observation,
record both matched placements, and repeat after reopen. Do not query or claim
an independent flat pattern of each rigid occurrence. No geometry change.

## S121 diagnostic retirement — issue #117

The direct product assembly now verifies all eight physical bodies against the unchanged production STEP, their ownership, placements, materials, nominal volumes and body-owned sheet patterns after reopen. Additive run 47903327875 passed all ten cases, with exact mounting-foot hole/bend/seat and spring-hole checks, 225 build tests, 26.22 s native / 50.43 s host. The eight standalone cases existed for historical feasibility; their artificial edit inputs were never product requirements. Retire the wrappers, synthetic parameters and redundant sidecars without transferring the artificial edit tests to CBPF. The remaining linked witness is also removed: its two artificially placed copies and 16-body inventory exercise generic linked assembly reuse, not a separate Latch product requirement. The actual eight-body product retains its direct nominal geometry, ownership and reopen checks. Historical linked source and evidence remain in Git. Final single-product full qualification [47905857406](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47905857406) passed 225 build tests and one actual product case: 9.39 s native / 36.11 s host, two native sessions and eight STEP comparisons (1.49 summed seconds). The additive ten-case run used six sessions and 16 comparisons (8.75 summed seconds). Both use the same S121 pin and full verification; runner variability prevents a controlled speedup claim. #127 merged as `2deb60855225703dca203db7eda3b973be138e21`. Permanent complete DEV regression 47911902725 passed all 55 remaining catalog cases, including the actual Latch. #117 is closed; no new upstream obligation was created (#642 closed as not planned).
