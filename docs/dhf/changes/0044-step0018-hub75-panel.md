# Change 0044 — HUB75 Panel verification specification

Catalog step0018, [issue #251](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/251).

## Objective and acceptance

- Preserve both panel representations, eleven Detailed inputs, eight closed Detailed bodies, six blind mount bores, ten edit/restore states and four edited reopens. Keep every independent expected value, tolerance, contact and appearance check.
- Reuse identical authored body and frame data with ordinary YAML anchors and aliases. Prove that expanding the aliases restores the original values and order before qualification. Do not introduce a new schema or test helper.
- Document nominal dimensions, all edit values and independent housing volumes, position and floor checks, reference provenance and absent source assets.
- Keep CAD source, model CI configuration, pin, process flags, shared infrastructure and publication unchanged.
- Select both variants in isolated full verification. Existing legacy YAML edits and edited reopens are full-only; a separate regression run would not establish these checks. Review measured CAD cost and prior rejected grouped-bore experiment before proposing any construction change.
- Integrate only after exact-head full acceptance and merge-policy checks; record permanent gates and retrospective.

## Status

Reserved; implementation prepared. Reused 33 identical body mappings via seven named aliases; changed Detailed YAML from 497 to 387 lines. Expanding only the added aliases reconstructs the original YAML byte-for-byte, including all pre-existing anchors and edit order. No changed-state values altered. Full qualification pending.

First CI [48280726906](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280726906) failed before CAD started: build.yml incorrectly listed a variant ID as a separate model owner. Select the single owner hub75-panel, which contains both variants. All 14 relative links in the new/updated model documents resolve. No geometry, contract or test change to address the selection failure.

## Acceptance result

Exact-head full [48280875977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280875977) passed at db97053cb057eaca0f18d752ed633ac7eb4fca7c: two variants, ten edits, four edited reopens. CAD 39.37 s, pipeline 54.11 s, CI job 77 s. Merged through #252 at 391981f3a1f193ad52685524dd8b6b1ae2e2422b; exact full and merged Git tree c94b31b7739475415505f449ecc7c50595e1ba53. Permanent DEV build, independent qualification and cleanup passed. See [final review](../history/reviews/step0018-hub75-panel.md). No performance improvement claimed for YAML reuse.
