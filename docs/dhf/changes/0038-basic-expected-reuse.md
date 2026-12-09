# Change 0038 — Reuse basic model expectations in Python

Issue [#228](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/228). Documentation and verification follow-up to steps 0003–0013; no new functional milestone. Step0014 remains separate.

## Objective and acceptance

- Audit all eleven basic owners. Read unchanged independent expected YAML through the existing test-runner contract. Use its nominal parameter values, body reference quantities, numerical limits and presentation expectations where duplicated in Python.
- Keep independent calculation logic, intentional changed-state inputs and independent edited-state reference volumes. Do not derive expected results from measured geometry or CAD source. Keep all existing tests, selected modes, assertions and edit/reopen transactions.
- Preserve expected YAML, CAD source, reference bytes, dependency pins, process flags and existing verification specification values. Explain ownership in affected model documentation.
- Qualify all affected owners in full and regression mode, and follow the existing DEV integration gate. No infrastructure changes, new framework, publication, MAIN or EXP changes.

## Status

Implemented for ten owners with Python tests; Hinge already uses YAML joint-motion checks and requires no Python changes. Reuse loaded model.contract and Body.tolerance rather than introducing new runner APIs. Python retains changed-state data and independent formulas. Nominal Sheet Metal Bracket volume now uses the existing YAML value 30855.259738563425 instead of the separately rounded 30855.259738561967 mm³ (difference 1.458e-9 mm³; existing 0.05 mm³ limit unchanged). Verification specifications retain their readable numeric examples. Full candidate [48259016228](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259016228) at `7cbc8bcad75effd56eadb5c7da245556670b3794` passed all ten owners, 48 Python tests and five STEP comparisons. CAD build and verification 41.24 s; total build pipeline 55.89 s. Static review found the bend angle limit must remain a separate 0.0001-degree constant, not the same numeric millimeter field. Restore the original unit-specific expression and document the existing contract reuse in the verification guide; no effective numerical change. Regression [48259381499](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259381499) at `d2507cbc24c3cba0be1bde4943c5ad04e20ddf2a` passed all ten owners, 19 Python tests, 29 edit transactions and five STEP comparisons. CAD build and verification 33.49 s; total build pipeline 48.96 s. The first full run executed 103 edit transactions. Final full qualification pending at exact acceptance head; test selection and all YAML contracts are unchanged.
