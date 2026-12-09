# Change 0036 — Basic reference documentation

Issue [#223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/223). Documentation follow-up to steps 0003–0013; no new functional milestone.

## Objective and scope

Audit all eleven basic model owners. Each existing reference directory must have a README that lists every other file with a relative link, purpose and known provenance. Keep original assets, source records, CAD code, verification contracts, dependency pins and activation unchanged. Do not create empty reference directories or change other owners, EXP, MAIN or publication.

## Checkpoints and acceptance

1. Inventory the DEV Git tree and existing provenance.
2. Add or complete owner-local README inventories; retain historical source records and identify unknown provenance.
3. Compare every listed path and reference blob against the original Git tree; require zero missing entries and zero changed reference assets.
4. Submit a DEV-targeted PR with the existing CI and merge policy. Record actual acceptance status.

## Status

All eleven owners inspected at `03d5c7c0ea1fc3988f8245169ff2117acfe0e220`: six reference directories, five owners without reference directories. All 16 non-README files are listed with relative links and original blob IDs in the six candidate READMEs. The candidate changes documentation and work-branch build selection only. CI and integration remain pending.
