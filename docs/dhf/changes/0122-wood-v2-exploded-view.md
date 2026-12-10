# Change 0122 — Wood LED Display V2 assembly review

Catalog #40. Follow the qualified V1 consumer (0121) and the accepted live capture adapter (0120). DEV base `648b06ef09f2b2dae3975ee71b1dbb59d4b1e7e0`. Exact CBPF S128 / SolidCraft 0.57.0. No integration before 0121 permanent gates pass.

## Objective and limits

Declare the same four named group movements as V1 on the independent V2 assembly. The V2 wood frame, including shelf and dividers, remains stationary. The existing display groups separate in world Y; the model owns the presentation only. Retain all V2 physical geometry, definition identities, parameters, independent references and tolerances. No V1 source import, no new generic helper or renderer, no Detailed representation substitution or cable routing. Use the existing snapshot configuration and gallery.

## Acceptance

- V2-01–V2-08 remain green: 26 physical bodies, 28 existing edit/restore transactions, seven edited reopens, 14 named checks and independent STEP/profile comparison including the retained rear-board correction.
- V2-09 reuses the panel-recess changed state: exact native stored group IDs, all 26 displayed bounds and volumes, stationary eight frame bodies, unchanged physical transforms and BOM, and restored envelopes and complete interference. No extra parameter transaction. Saved/exported model remains assembled.
- Candidate full qualification and predecessor permanent acceptance before governed integration. Inspect actual generated DEV PNG and gallery provenance after publication; visual quality is distinct from geometry acceptance.

## Status

Accepted via #393. Exact candidate `99887e91f6a1ef24f2a8b9d3dec6aef29efba5fa`, full 48578978056: 28 edits, 14 named checks, 26 bodies and independent STEP; 36.30 s CAD / 50.85 s pipeline. DEV `3619d4ae42a249c8713320fb5d774cb9f90456ba`; ordinary 48579398790, full 48579426139 (47.58 s / 62.23 s) and cleanup 48579405244 passed. Inspected V2 PNG 235b4cbf2d1f5a4b1a5dc07efe0bea31d69acf9e, build 756b0df474b6c3b69c353ec5ca55889ee9590e94 and exact generated gallery. Ordinary PNG and STEP byte-identical. First composition superseded by 0123.
