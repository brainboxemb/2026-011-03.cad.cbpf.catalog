# Simple MFT assembly — S114 candidate

Maintainer requested completion while #175/#594 remain open. Reuse accepted
SimpleMFT, GuideRail, MountingRailM8 and FlexBenchDog. Native extension Box,
original seven bodies/six definitions, identical long rail pattern direction.
Preserve all source occurrence frames; the 519 mm rail has five full units.
Use the current Installed dog to avoid intentional free-state interference;
this is a geometric fit representation. Reference and expectations are
independent of candidate output. Full native qualification pending; keep the
owner process-disabled until acceptance.

First run 47785777821: all seven native bodies, placements, zero-interference
baseline and four saved root edits passed. Historical reference check failed
on the left rail: commands request five repeats but retained STEP has only
four openings; candidate has 20. Exact delta 2057.522646217956 mm³ and 16
missing-cut regions. Keep command intent, no tolerance relaxation. Strengthen
all three rails' independent local bore checks and explicitly account for the
historical defect. Remaining reference checks must still run.

Full run [47786483129](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47786483129)
at 62c7e412 passed all seven bodies, six component definitions, linked rails,
zero unwanted interference, four saved root edits, all 150 local cylindrical
axes (100 openings), five unchanged historical STEP matches (max deviation
0.000001345 mm), exact old left-rail missing-cut delta and current Installed
bench dog/approved logo. Native 107.28 s, host 121.15 s. Activate canonical
owner on current dev including Latch #86, then qualify the exact activation
commit before merge. Partial 21st left-rail opening remains in #175/#594.

## Installed left corner sets (2026-12-07)

Maintainer requested the corner pieces. Add the two existing functional
brackets and linked inserts at (-384.5, ±259.5) using the accepted standalone
corner interface. No right cross rail exists. The upper corner is rotated
−90° about Z; the cross-rail end phase puts its last transverse slot and
adjacent round hole at 31.5/56.5 from the upper end, so add optional independent
X-arm hole centres to the existing bracket class. Default bracket geometry
and public parameters remain unchanged. Preserve all seven previous body
checks/reference bytes and add independent geometry and local bore checks
for four new bodies, zero interference and native root edits. Nominal M8
slot fit is a geometry check, not a physical load test. Candidate pending CI.

## S121 actual length-driven consumer candidate

The accepted S121 snapshot is 84e953381052c73319491a52aea43ddcc3c7234a.
Restore the previously rejected exact consumer diagnostic, preserving the
canonical assembly name and reference ownership. No native success claimed
until the actual candidate passes; see docs/changes/s121-catalog-mft.md.

Focused actual S121 run [47880199845](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47880199845)
at a02da896 passed 11 closed bodies, independent poses, linked pair,
40/40/21 openings, four edits and two exposed root parameters. Original
STEP difference of exactly 17 missing regions and 2210.920725 mm³ passed;
other unchanged reference checks and current Installed dog passed.
Native 121.12 s / host 135.24 s; 213 build tests. Await final full S121
qualification and permanent integration, not yet accepted DEV.

## Independent extension and guide verification

Focused diagnostic #118 run 47882457668 passed all 11 bodies, four edits and both independent profiles; sampled comparisons reduced from seven to four. Native 67.025 s, host 84.468 s (different runner from 47880199845). Current dog retains its independently asserted installed/logo geometry and immutable historical signature. Exact reconciled candidate and permanent regression still required.

## S121 accepted production and independent complete profiles

#115 merged 46a5e6e on S121; permanent qualification 47883726507 passed. #118 merged 93e62241; permanent 47884843407 passed. #120 merged c6a52e6f, permanent 47889348500 passed; exact targeted run 47884948464 passed all 224 build tests and both models, all 11 edits, 87.73 s native / 108.51 s host. #121 merged 5a62fd01, permanent 47891712335 passed; three remaining rail comparisons replaced by independent folded section and complete opening geometry, exact historical left-rail subset and 17 added openings. #122 merged 8affd60e, permanent 47893469192 passed; reused owner-local independent folded rail drawing. No reference bytes or geometry tolerances changed. Final full DEV run 47894340275 passed all 64 cases, assembly 69.32 s native (not a controlled runner comparison). Four assembly edits, 11 closed bodies, original reference discrepancies, installed dog and approved logo checks remain. No sampled assembly comparison after #121. Actual active labor not measured.
