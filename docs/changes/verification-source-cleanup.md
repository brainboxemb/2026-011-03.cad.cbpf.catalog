# Verification source cleanup

The Latch consolidation #127 is merged; one actual model replaces ten former cases. This change converts the 65 remaining catalog-owned expectation files to readable YAML, retaining the existing fields, numeric tolerances and independent references. It does not replace the model verification runner or change test selection. Source-side JSON is rejected; generated evidence remains JSON. The new manual documents the authoring contract and examples. Existing large assembly and edit tables still require a separate design-specific simplification; no tests are removed merely to reduce size.

Qualification: pending exact-branch host tests and full native catalog gate. No claim of numerical equivalence or successful integration until verified.
