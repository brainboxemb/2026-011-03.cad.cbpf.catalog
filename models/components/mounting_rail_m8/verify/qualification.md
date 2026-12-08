# Mounting Rail M8 — S110 native candidate

Status: parked until actual native qualification and downstream impact pass.
The historical source and production references are unchanged. See
[reference/README.md](../reference/README.md) for exact identities.

S107 probe #63 established the 250→1000→250 four-fold blank without
perforation. S109 upstream #413 now supports a receiver-preserving
multi-profile physical cut, one applied feature pattern and subsequent
native folds. Preserve the original four-opening product repeat and
station at 12.5 mm; one sketch and one cut are sufficient on S110.
Do not use metadata-only sheet.perforate.

The independent analytic cross section is
55 × 1.25 + pi × (2.5² − 1.25²) = 83.4762155637 mm².
One repeat removes 411.504529244 mm² through 1.25 mm.
The predicted default volume is 19840.292567816 mm³;
the original full STEP is the independent surface oracle.

Qualification requires the original 250 mm STEP, one native cut and one
native feature pattern, four folds, native material, saved length/count/pitch
edits, actual cylindrical opening positions and a reopened 1000 mm / ten
repeat state. The original source supports the same nominal 27/18 profile.
No acceptance is asserted until CI passes. Keep process:false.

## First candidate: component ownership blocker

Run 47685699339 at 19f2417d failed before geometry execution:
`INVALID_BODY_COPY: Sheet creation currently requires one standalone sheet root.`
The S110 component candidate therefore cannot yet be accepted as a reusable
native occurrence. Isolate the same public sheet geometry as one standalone
root with the same material, parameters and independent reference. This is a
diagnostic, not a component-ownership workaround to publish. Keep parked.

## S110 standalone evidence and verification layout

Full native run 47685865969 at 6aa68969 passed: one multi-profile cut, one pattern, four folds, exact original STEP within 4.9e-10 mm and saved length/count/pitch edits including reopened 1000 mm rail with 40 openings. This is not a reusable component qualification. Synchronize this draft with dev #82's model-local verify/ layout without changing geometry or retained reference bytes. Keep process:false until the accepted S112 pin and component/assembly checks are available.

## S112 component qualification candidate

Exact accepted upstream source 33de6e39 (archive snapshot/step0112 at 4bc0de06; identical source tree). Restore the reusable @component and keep material at the standalone entrypoint. Retain the proven fabrication geometry, independent STEP and existing design checks; require actual native component creation. Keep process:false until component evidence, catalog pin #87 and downstream acceptance are established. This branch's pin is temporary until #87 integrates.

## S112 one-repeat boundary

The standalone component at 6edb42fa passed full run 47694150645 (19.30 s native; 37.64 s host), exact original STEP, six saved edits and 1000 mm reopen. The downstream MFT corner at ae98fe0a fails before native execution: BodyPatternIR rejects original-inclusive count=(1,1). Historical production command JSON cb5db68f explicitly emits solid.pattern.rectangular with count1=rail_repeat_count=1. Add a saved 2→1→2 edit to the standalone native component to distinguish a CBPF validation boundary from a native engine limitation. No conditional skipped feature or artificial extra perforation.

## S114 limited production acceptance candidate

Run 47776675873 passed the original explicit-repeat rail and corner assembly.
Maintainer approved publishing this bounded design on 2026-12-07 with the
100 mm minimum documented in code and a link to existing CBPF #175/#594.
Keep explicit repeat count and pitch; do not claim automatic partial repeats.
Move the fixed fold pick to Y25, a material point inside the minimum blank.
Require direct creation at 100 mm (one full repeat) and saved edits through
100 and 2000 mm (20 full repeats, 80 openings), including long-state reopen.
All original 250 mm reference bytes and tolerances remain unchanged. The new
minimum-length expectation is independently calculated from the same analytic
section and cut area; no new public product variant. Qualification pending.

## S116 automatic-length diagnostic

Use accepted CBPF dev a0ad4a96 (archive 516e7a0a), runtime unchanged. Preserve the existing 250 mm explicit-repeat reference and minimum-length internal case. Add two internal cases only, one nominal 250 mm and one directly constructed 50 mm. Independent section, full opening station/volume and four bends, native optional-cut identity, length edits on both sides of thresholds and reopen. A length-only 250 mm rail has 10 openings, whereas retained explicit-repeat reference has 8; do not overwrite or compare different designs as equivalent. Exact tangent-at-end threshold behavior and linked corner / Simple MFT qualification still require evidence. S116 has one automatic switch per document; confirm multiple independent rail definitions separately. No production activation from this probe.

Standalone S116 candidate 3c07011f, full 47830120255 passed all four cases, native 39.65 s / host 55.74 s, including both direct 50 and 250 construction, 24 new saved length edits and short/long reopened checkpoints. Historical explicit-repeat geometry also passed. Add linked corner as next independent internal case. Exact tangent-at-end thresholds and full Simple MFT independent multiple definitions remain open.

Exact threshold run 47832685653 at 4b0330a7 passed all six cases (125.72 s
native, 141.66 s host): 28 nominal edits including 68.75, 91.7 and 142.5 mm
in both directions, plus direct short construction and two short-case edits.
The 91.7 mm transverse switch reactivated at equality. Geometry at exact
tangency is not evidence of manufacturing edge clearance.

## S116 activation candidate

Promote the qualified length-only source and actual linked corner to their
existing public model IDs. Keep the old exact-reference 250 mm and 150 mm
cases internal as explicit_repeat; retain minimum-length and direct 50 mm
cases. New rail verification checks the exact two added cut regions and
station positions against the original unmodified STEP. New and historical
geometry contracts both run. Simple MFT keeps its existing explicit-repeat
source while the fixed-length and multiple-independent-switch API gaps
(CBPF #620) are resolved; no new local workaround or additional public variant.
Full native qualification of this exact activation candidate and consumers required.

Activation candidate 0d94f7a7, full native run 47834591538 passed all seven
cases including unchanged full Simple MFT, native 166.86 s / host 184.71 s.
Standalone length-only rail 28 saved edits, short direct case two, linked
corner three; original explicit-repeat cases retained (12 and two edits).
Original 250 mm STEP remains byte-identical; exact two additional cut regions
at Y212.5 and 237.5, 222.4104647545537 mm³ removed, no added material, no
unlisted regions. Both 150 mm linked rails similarly have two complete
additional cuts; original insert and intentional bracket delta unchanged.
Reconcile onto S116 Latch DEV cfd2b45c; requalify exact head and consumers.

## Accepted S121 independent folded-rail verification

The length-driven rail and historical explicit-repeat cases are active/retained under their established public/internal IDs on S121. #121 qualified the independent folded-section and opening geometry in the actual Simple MFT assembly; #122 moved the independent drawing to this owner and reused it for both current and historical reference checks, preserving all edits and reopen checkpoints. #122 merged 8affd60e; permanent regression 47893469192 passed. Final full DEV run 47894340275 passed all 64 cases, standalone length-driven rail 24.03 s with 28 edits; explicit-repeat case 18.96 s with 12 edits. Original STEP is unchanged and the two added stations remain explicitly checked. No tolerance relaxation. Runner variation prevents direct timing claims; active labor not measured.

## Obsolete diagnostic retirement

The accepted S121 public length-driven rail and both real consumers use the same component. The 250 mm production test already checks its 28 native length states, including 100 mm, 50 mm, long stock, threshold boundaries, reopen and restore, and independently checks the two additional openings against the immutable original STEP. Retire the obsolete explicit-repeat and one-repeat 100 mm model roots and the unused explicit-repeat implementation. Move the six unchanged section/rule constants into the actual component. Keep the 50 mm real product variant under cbpf/variants/short.py: it tests direct creation with the transverse cut initially suppressed and subsequent reactivation, not a synthetic API test. Original reference bytes and prior Git evidence are unchanged. Focused full qualification 47912731207 passed all four cases; permanent impacted full 47913204158 passed all five cases, including the additional affected bracket. #131 merged a4d2952b.
