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

All eleven owners inspected at `03d5c7c0ea1fc3988f8245169ff2117acfe0e220`: six reference directories, five owners without reference directories. All 16 non-README files are listed with relative links and original blob IDs in the six candidate READMEs. The candidate changes documentation and work-branch build selection only. 

Accepted on DEV through [PR #224](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/224), merged revision `db3dc6726522b08d9df5195ce3d6b2eac71906a9` at 07:37:46 UTC on 2026-12-09.

## Final review

| Evidence | Result |
| --- | --- |
| [PR CI 48253330799](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253330799) | Passed, exact head `a6ec689cb4d38a6913b96ebd61cd7a8b2e2a0c07`; baseline for affected owners |
| [Merge policy 48253590072](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253590072) | Passed |
| [DEV CI 48253609693](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253609693) | Passed |
| [DEV qualification 48253622819](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253622819) | Passed |
| [Branch cleanup 48253612994](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253612994) | Passed |
| Merged reference inventory | 16/16 non-README files, all original blobs unchanged |
| README relative links | 18/18 resolve in candidate tree |

PR CI job time was 36 s (selected project item step 25 s, including pipeline overhead); no separate CAD timing is claimed. Permanent runs completed by 07:38:21 UTC. The interval from PR creation at 07:35:44 UTC to permanent completion was 2 min 37 s, not active labor. No failed qualification observed. Active labor was not separately measured. No geometry, verification, dependency or activation changes; publication remains frozen. Unknown historical timestamps remain explicitly unknown. No extra step or infrastructure change. The next functional identifier remains step0014.
