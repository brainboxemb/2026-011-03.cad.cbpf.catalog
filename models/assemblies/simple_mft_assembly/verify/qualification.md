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

## S119 fixed length-driven consumer qualification

Accepted CBPF S119 `180869b7` (archive `a0821354`) permits fixed numeric
occurrence drivers and independent automatic sheet switches. Reuse the fixed
1000/1000/519 mm diagnostic source and independent geometry oracle from the
previous rejected S116 candidate `d7fa189d`. Retain the current published model
until qualification. Verify exactly two original editable user parameters,
linked long-rail identity, independent cross-rail definition, 40/40/21 complete
openings, 11 closed bodies, existing contacts, four saved native edits, original
placements/materials and all historical STEP checks. The extra complete round
at 512.5 mm accounts for the exact 17 missing regions in the historical cross
rail. Reference bytes and tolerances unchanged. No hidden rail drivers or
conditional model workaround. Native results pending.
