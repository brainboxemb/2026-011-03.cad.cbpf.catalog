# Mounting Rail M8 — retained source and native migration gate

Status: **parked diagnostic only**. The production owner remains disabled.
The temporary `flat_fold_probe.py` intentionally checks the original blank
and four native folds without holes. It is not the finished rail, does not
replace the retained SCPF source, and must not be published or integrated as
an accepted product.

## Independent production reference

Historical SCPF main build source:
`02cda9b13966053e248c0cd2316a713636918cd5` (Forge v0.27.0).
Both historical build scopes contain the exact same 250 mm production STEP
blob `8c382d51da3b1c5527d904ff881b5def628e8a7b`, retained byte-for-byte as
`production-reference.step`. The original native command plan is retained
as `production-commands.json`, blob
`f521ae3c6fb116d11a8fea61a2571b8c6b1f4e01`. These files are references,
not new CBPF output.

The original command plan explicitly has four separate physical
`solid.extrude` cuts of the flat sheet, one native
`solid.pattern.rectangular` containing all four feature names, then four
`sheet.fold` operations. The 12.5/37.5/62.5/87.5 mm centers and 100 mm
repeat pitch are preserved. For two repeat units, there are four round holes
and four slots. For the 1000 mm consumer rail, ten repeat units imply 40
physical openings, with the same first center 12.5 mm from the start.

## Current S107 constraint

The accepted CBPF sheet IR at bfc300f6c6aced8dbbc8c9f28967f5ee1e4928d0
explicitly defines sheet.perforate as manufacturing metadata, not physical
Boolean holes. Sheet continuation currently accepts the native sheet base,
contour flange, fold, edge flange, hem, path flange and perforate families;
a general Boolean/pattern result is not in this sheet continuation list.
The original mixed-hole native feature pattern and subsequent fold chain
need a receiver-preserving physical-cut / feature-pattern path. Do not
substitute metadata perforation or a generic solid approximation.
See upstream CBPF #413.

## Acceptance

1. Independently validate the unperforated formed section against the
   source-derived dimensions and native four-fold history.
2. Restore the actual four physical source cuts and one repeated feature set
   before folding, using supported public CBPF operations.
3. Compare the full perforated default rail to the pinned original STEP.
4. Verify native saved length, repeat count and pitch; retain the
   1000 mm / 10-repeat consumer case without changing the product station.
5. Keep process:false until these gates pass.

First feasibility run 47660983879 failed during model loading: the fixed
fold API rejected an unevaluated scalar x coordinate. The probe now
explicitly evaluates only the constant fold-pick positions using public
num(). The first baseline selection also expanded the downstream MFT
corner bracket. Use exact full selection of mounting-rail-m8 (there is no
product geometry acceptance contract for the incomplete probe), to avoid
running any unrelated consumer. Neither failure proves a native fold defect.

## Independent unperforated profile check

Run 47661138201 at 4f3df055 passed exactly one model. Native 1.70 s, host
20.75 s. Closed bounds [-13.5,0,0]..[13.5,250,18], volume
20869.0538910617 mm³. This matches the independent analytic profile:

- BA = pi/2*(1.25+0.4*1.25) = 2.748893571891069 mm.
- Developed width = 65.99557428756428 mm; subtract four bend allowances
  to obtain 55 mm of straight neutral-axis span.
- Formed cross-section = 55*1.25 + pi*((1.25+1.25)^2-1.25^2)
  = 83.47621556370217 mm²; length 250 gives 20869.05389092554 mm³.
- The 4-feature repeat removes analytic area 411.504529243786 mm²
  (two round R6.25, longitudinal slot width 6.4 and center span 3.6,
  transverse slot width 8.4 and center span 6.6). Two repeats through
  1.25 mm remove 1028.7613231094651 mm³, predicted perforated default
  volume 19840.292567816075 mm³. This is a prediction, not a measured
  CBPF or production STEP result.

Add the independent profile envelope/volume and native command-count
contract. Probe 250→1000→250 on the same saved sheet: the fixed numeric
fold picks must not be assumed associative. The original perforated
reference is not compared to this unperforated diagnostic.
