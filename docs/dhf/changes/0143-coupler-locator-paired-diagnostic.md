# Change 0143 — Paired coupler locator timing (diagnostic)

Refs #415 and 0139/0141. Never merge. A is exact C1 `1caaad5881e5144b4efd624364a9a91fc9bfdd66` (two-cylinder locators); B is exact C2 `f69a94dde2a9c514afbc59cf4aac2e678507a4ed` (revolved locators). Both already passed full 25-case proof. Separate EPYC 9V74 hosts measured 115.46 versus 143.51 s CAD batch; unrelated phases also increased, so attribution is uncertain.

Reuse the historical paired diagnostic approach on one Ubuntu Actions host: warm the same pinned runtime image, run A/B/B/A with the exact source trees and ordinary full CAD checks for the same two owners, 25 cases, 19 references, 42 edits and three workers. Check all source identities, successful evidence, equal inventories, runtime image and host environment before comparison. Preserve raw performance/host/plan receipts and per-trial results. Compare mean CAD wall time, model creation, parameter edits and snapshots; per-model/phase sums overlap across workers. No change to source geometry, existing checks, tolerance, pin, production workflow or published inventory. If inconclusive, retain the two-cylinder locator construction.

## Result

Exact diagnostic `ca9f1ed5724eb382bdf0d257b4c9e7d39439224d`, run 48891541800, completed 2026-12-11 22:53 UTC. All four trials passed, each with 25 full cases, 19 STEP comparisons and 42 parameter edits. Same pinned image, environment and three workers.

| Trial | CAD build and verification (s) | Pipeline (s) |
| --- | ---: | ---: |
| A1 | 140.58 | 153.34 |
| B2 | 136.52 | 143.35 |
| B3 | 133.48 | 140.21 |
| A4 | 136.08 | 142.83 |
| A mean | 138.33 | 148.08 |
| B mean | 135.00 | 141.78 |

Model creation worker sum 156.26 to 151.17 s; parameter changes 32.59 to 29.12 s; snapshots 26.60 to 27.10 s. Worker sums overlap. The earlier cross-host slowdown did not repeat. The 2.4% CAD mean reduction is modest relative to trial spread and not a guaranteed speedup. Adopt the simpler shared profile in Change 0144. Retain the diagnostic branch and results; do not merge its workflow.
