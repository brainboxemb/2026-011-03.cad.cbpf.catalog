# Step0040 — Coupler model source

Accepted on DEV on 2026-12-09; #133, #318, Change 0067, PRs [#319](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/319), [#320](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/320), [#321](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/321).

## Source and decisions

Short unique module imports replace repository-qualified owner paths; shared dimensions are module-qualified. Physical contour methods and comments describe the actual construction. Four Center/Edge/Corner families use native Path2D radii and cadmath bounded inner radii with the outer radius retained at 6 mm. Edge uses a full symmetric contour because the mirrored-half native Small edit failed. Original OpenSCAD code carries the same independent clamp defect. The existing provisional 0.25 mm straight tangent margin is retained as a design choice for supported states, not a manufacturing tolerance or arbitrary-parameter guarantee.

The Small and Corner Large geometry corrections are intentional. Revised volume expectations come from independent source replay, never candidate measurements. Medium geometry is unchanged; 26 reference blobs unchanged. The four plain and four patterned members each passed three native parameter changes (24 independent comparisons). The standalone Edge replay's optional candidate-helper now uses the short owner import; running it outside Forge requires the owner cbpf path. That standalone helper was not exercised by the import-only run.

## Acceptance evidence

| PR | Qualified source | Full run | Cases / edits | CAD / pipeline (s) | DEV primary / impacted |
| --- | --- | --- | --- | --- | --- |
| #319 | 99c378a1f69c99080c104829fb40e89530faa896 | [48347709402](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48347709402) | 15 / 21 | 102.75 / 117.95 | [48348416458](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48348416458) / [48348451401](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48348451401) |
| #320 | 90b60618e279564ed19572d5016e5e7e0e4df082 | [48354452407](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48354452407) | 15 / 21 | 101.18 / 118.40 | [48362662299](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48362662299) / [48362685379](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48362685379) |
| #321 | eb55920a004633d8326aa93b6962564e4793c033 | [48362932854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48362932854) | 8 / 11 | 88.33 / 105.55 | [48363714192](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48363714192) / [48363736577](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48363736577) |

All listed gates passed. Squash DEV revisions respectively 8085e671c5cc6abb26c9ff0ca9bfeff3b79d, 16faa15ba7234446fd4e538e7ee4db55e02d209c, 562b0c9bb5ae7b56e29ef4762b31f0d064f31eeb. S128 and SolidCraft 0.57.0 unchanged. Final frame imports cover tube, clamps and mechanical/display frame; no changed geometry there.

## Rejected work and improvements

- [48347987724](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48347987724) rejected legacy radii; [48351956863](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48351956863) exposed intentional mismatch with old volume expectations.
- [48352264623](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48352264623) confirmed Corner and Center geometric edits but Edge mirrored Small failed. Retained full contour and updated operation witnesses.
- [48352627995](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48352627995) passed four plain members / 12 edits. [48353256852](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48353256852) passed Edge and both Corner patterned members / nine edits; Center independent replay used stale unfixed rectangle coordinates. Corrected oracle coordinates, then [48353980793](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48353980793) passed three Center edits.
- Initial #321 full run [48349269924](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48349269924) passed; reconciled with accepted #320 by scoped source tree transfer after old base was inaccessible, preserving all new radius work. Requalified exact final head before merge.

## Chronology and limits

#319 opened 16:20:09, merged 16:23:28 UTC. #320 opened 16:21:26, merged 17:31:22 UTC. #321 opened 16:27:26, merged 17:36:32 UTC. These are elapsed timestamps, not measured active labor. Permanent DEV remains restricted; no release or publication. Continuous parameter ranges, manufacturing/installed fit and numeric rail-entry selector adoption remain separate. No CBPF API change.
