# Change 0038 — Reuse basic model expectations in Python

Issue [#228](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/228). Documentation and verification follow-up to steps 0003–0013; no new functional milestone. Step0014 remains separate.

## Objective and acceptance

- Audit all eleven basic owners. Read unchanged independent expected YAML through the existing test-runner contract. Use its nominal parameter values, body reference quantities, numerical limits and presentation expectations where duplicated in Python.
- Keep independent calculation logic, intentional changed-state inputs and independent edited-state reference volumes. Do not derive expected results from measured geometry or CAD source. Keep all existing tests, selected modes, assertions and edit/reopen transactions.
- Preserve expected YAML, CAD source, reference bytes, dependency pins, process flags and existing verification specification values. Explain ownership in affected model documentation.
- Qualify all affected owners in full and regression mode, and follow the existing DEV integration gate. No infrastructure changes, new framework, publication, MAIN or EXP changes.

## Status

Implemented for ten owners with Python tests; Hinge already uses YAML joint-motion checks and requires no Python changes. Reuse loaded model.contract and Body.tolerance rather than introducing new runner APIs. Python retains changed-state data and independent formulas. Nominal Sheet Metal Bracket volume now uses the existing YAML value 30855.259738563425 instead of the separately rounded 30855.259738561967 mm³ (difference 1.458e-9 mm³; existing 0.05 mm³ limit unchanged). Verification specifications retain their readable numeric examples. Full candidate [48259016228](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259016228) at `7cbc8bcad75effd56eadb5c7da245556670b3794` passed all ten owners, 48 Python tests and five STEP comparisons. CAD build and verification 41.24 s; total build pipeline 55.89 s. Static review found the bend angle limit must remain a separate 0.0001-degree constant, not the same numeric millimeter field. Restore the original unit-specific expression and document the existing contract reuse in the verification guide; no effective numerical change. Regression [48259381499](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259381499) at `d2507cbc24c3cba0be1bde4943c5ad04e20ddf2a` passed all ten owners, 19 Python tests, 29 edit transactions and five STEP comparisons. CAD build and verification 33.49 s; total build pipeline 48.96 s. The first full run executed 103 edit transactions. Final full qualification passed at exact acceptance head; test selection and all YAML contracts are unchanged.


## Final review

Accepted through [PR #229](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/229), DEV revision `184fc4f14dbb38664e73dd503aa68c1f25f86f26` at 08:19:59 UTC (2026-12-09).

| Evidence | Result |
| --- | --- |
| [Final full 48259624083](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259624083) | Passed, exact head `af3eabbc8d42a6ece89b139739fc5013f74ac6d3`; 10 models, 48 tests, 103 edits, 5 STEP comparisons; CAD build and verification 25.67 s, total build pipeline 43.79 s |
| [Regression 48259381499](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259381499) | Passed; 10 models, 19 tests, 29 edits, 5 STEP comparisons; 33.49 s / 48.96 s |
| [Merge policy 48259824065](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259824065) | Governed merge; candidate and merged Git file inventories identical |
| [DEV build 48259849145](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259849145) | Passed |
| [DEV qualification 48259871669](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259871669) | Passed; Bolted Flange only, 9 tests, 16 edits; 6.29 s / 24.54 s |
| [Branch cleanup 48259852780](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259852780) | Passed |

All eleven basic owners reviewed; ten Python sidecars changed, Hinge unchanged. All eleven expected YAML files, CAD source, reference bytes, test names, owner CI settings and activation are unchanged. Independent formulas and deliberately chosen edit states remain Python code. No new framework. The angular limit remains independent of the millimeter limit. The only nominal-value consolidation difference is the documented 1.458e-9 mm³ Sheet Metal Bracket rounding difference. Fixed design dimensions within independent formulas and readable specification tables are not removed merely because the YAML contains their nominal geometric consequences.

Elapsed from issue creation (08:11:03 UTC) to permanent acceptance (08:21:06 UTC): 10 min 03 s. Active labor not separately measured. No failed qualification. An extra full run was necessary to establish the final exact head after the dimensional-unit review and guide update; avoid repeating an identical CAD run solely for a report. Runner timing varies; no performance improvement claim. No new functional step. Publication remains frozen. Step0014 Corner Bracket remains parked in #227 pending adoption of this pattern; reconcile its change index with DEV before further integration.
