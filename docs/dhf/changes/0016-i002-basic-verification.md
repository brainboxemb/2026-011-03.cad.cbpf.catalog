# Change 0016 — i002 Basic model verification contracts

Refs #168, Change 0015. Pilot full run 48053940439 passed 245 build unit tests and the actual Bolted Flange (15 edits, 16 face observations, 248 rays); native 4.66 s, host 25.91 s. Continue approved i002 scope with the Basic model owners.

## Scope and acceptance

Consolidate active verification.md for Basic owners; separate historical migration/qualification notes without discarding evidence. Describe actual nominal and edited requirements, independent source/formula, current tolerance and limitations. Preserve existing reference blobs, expected YAML, public geometry and all executable test conditions. Existing requirements and historical notes may differ from current code; distinguish historical evidence from current verification, do not claim new coverage. Retain historical file paths as pointers where appropriate. Apply Stepdown, descriptive test documentation, existing probe types and diagnostic messages when behavior-neutral. Do not invent new generic test mechanisms or requirements.

Ordered work: inspect current executable contracts and retained notes; author current contracts and archive original historical blobs; review test inventory and executable expressions; run existing full owner qualification; record evidence and remaining gaps. Later owner groups remain separately identified changes within i002. Integration only after i001 report and exact current DEV reconciliation. No gate/CI architecture changes.

## Status

Accepted as part of i002 / PR #169, DEV 238bf59f. Full candidate and independent permanent DEV qualification covered all 52 active native cases. See the [i002 review](../history/reviews/i002-engineering-quality.md).
