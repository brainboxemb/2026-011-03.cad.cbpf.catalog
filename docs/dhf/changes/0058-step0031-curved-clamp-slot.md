# Change 0058 — Curved clamp slot qualification

Step0031, #296, #133 A02; reserved on DEV f362355f2279b42b6f8dca833086135bf0066147, S128.

## Objective

Use the public curved-slot primitive for the existing Free clamp ring if
both nominal and edited geometry remain identical. Historical S121 draft
#136 failed its first native edited envelope assertion. Establish whether
the accepted S128 pin resolves the actual consumer failure.

## Acceptance

- Both Free variants retain exact independent nominal and four edited
  geometry states each, complete 270-degree bore, material and existing
  STEP reference/tolerances. No physical design or parameter changes.
- Diagnose actual versus expected values on any failed native edit.
  Test actual clamp owners first; only expand to affected assemblies
  after the component candidate passes. Keep existing edit transaction
  count and independent geometry assertions.
- Distinguish a missing feature or association from an incorrect consumer
  orientation or test assumption. No private API, baked parameters or
  tolerance relaxation. If blocked, record exact rejected evidence and
  retain the accepted four-arc construction.
- No pin, process flag or publication change. Use normal exact-head
  qualification and policy integration for any accepted code.

## Checkpoints

Reserve change; review source and historical failure; focused actual
component full qualification; investigate and verify any public alternative;
qualify consumers if accepted; integration and retrospective.

Candidate A reproduces the historical slot plus +45 degree solid rotation on S128. Preserve all original assertions, add actual/expected diagnostic text only. Full component-owner gate before assembly expansion.

Candidate A rejected: exact run 48326571726 (71a008b) passed nominal geometry on both variants but failed first interference edit 0.4 → 0.3 mm. X-min correctly moves to -8.9; X-max 5.086574669942 instead of 5.136574669941 mm (error -0.05 mm). Female volume 1042.813095338 vs 1074.699294706 mm³; male 1195.829367749 vs 1227.708487681 mm³. Similar volume deficit in both variants points toward shared ring behavior, not yet proof of cause. CAD batch 2.65 s; pipeline 13.73 s. Candidate B rotates the sketch plane +45° rather than the body, using the documented public Plane API, to isolate downstream rigid rotation. Same actual component gates, no changed expectations.

Candidate B rejected: exact run 48326810091 (e0021fc) gives identical edited bounds and volumes, so solid versus sketch-frame rotation is not the differentiator. CAD 1.61 s, pipeline 15.55 s. Candidate C retains B solely to inspect the actual edited native sketch and cylindrical surfaces, before restoring accepted source. No assertions removed.

Candidate C rejected: exact run 48327075153 (7da9031) proved the incorrect sketch before extrusion. Native k7 radius updates to 5.85 mm, k8 sweep 270°, k13 distance_x fixes outer start to 6.8 mm; no explicit width dimension. Actual outer R6.8, inner R4.9, caps R0.95 and wall 1.9 mm despite fully constrained status; expected R6.85/R4.85/R1 and 2 mm. CAD 1.82 s, pipeline 15.80 s. Upstream [CBPF #791](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/791) opened with exact diagnostics and minimal regression proposal; backend/engine ownership of fix to be determined. Do not retry on S128. Restore common.py byte-for-byte; retain clearer failure messages and extend the same existing cylindrical observation with independently derived lip centers/radii/sweep and bore angular direction. No additional face query, no extra native edit or altered reference. Final full component gate pending.

Accepted verification-only via #297; full 48327586701 and permanent 48327925758 / 48327960694 / 48327930284 passed. Original model source unchanged. See [final review](../history/reviews/step0031-curved-clamp-slot.md).
