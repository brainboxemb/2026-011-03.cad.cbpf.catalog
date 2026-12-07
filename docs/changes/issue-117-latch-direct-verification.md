# Issue #117 — direct Latch qualification

Initial source: catalog `b5f7458fbdf00c10ba8d78b62e755420e6c492cb`, CBPF S121. No release-source changes.

## Assertion inventory

| Diagnostic | Unique product proof | Direct replacement or disposition |
| --- | --- | --- |
| Pull bail | Six folds, two openings, original formed shape and placement | Actual product assembly already requires counts, bounds, volume, material and exact original eight-body STEP. Diameter edit/restore tests the generic native editing mechanism, not a configurable product. Artificial edit is outside product scope. |
| Operating handle | Two folds, seven openings, original shape and placement | Same direct assembly checks and STEP. K-factor edit is not a product configuration; artificial edit is outside product scope. |
| Mounting foot | Four R0.6 90° folds, seven exact developed circular openings, 0.4 mm annular underside seat, original formed body | Add full native geometry expectations directly to the body-owned flat-pattern contract. Retain all standalone checks until exact focused run succeeds. |
| Locking spring | Two rolls (90° R0.8, 262° R1), developed 34.62964534 × 8.4 × 0.7 mm, exact rivet hole and no pockets | Existing direct roll and flat-size proof; add exact hole location/radius and empty pocket inventory. Width edit is not a product configuration; artificial edit is outside product scope. |
| Both bail rivets | Independent turned profiles and nominal shape, material, two distinct placements | Direct eight-body STEP, nominal world bounds and volume for each; shank diameter edit is a diagnostic-only parameter. Artificial edit is outside product scope. |
| Locking rivet | Independent turned profile and nominal shape/placement | Direct eight-body STEP, bounds and volume; synthetic shank edit is generic mechanism scope. |
| Hinge pin | Nominal cylindrical dimensions and original placement | Direct eight-body STEP, bounds and volume; diameter/length edit is generic cylinder mechanism scope. |
| Linked assembly | Two linked Latches, sixteen bodies, definition/occurrence ownership, body-owned sheet patterns and reopen | Historical generic two-copy linked-use witness; retire, since no separate product-specific linked configuration is required. |

All eight diagnostic scripts compare nominal restored geometry to the same pinned historical STEP. Their separate native command counts are diagnostic implementation proofs, not new product dimensions. The artificial edit scenarios were created by the catalog, not required by the actual fixed product. Do not reproduce them upstream or treat missing equivalent generic edits as a blocker. CBPF #642 was closed as not planned. The actual product has no native user parameters; the standalone edit contracts must not be reintroduced as synthetic product inputs.

The direct assembly verifier already resolves each sheet definition once and checks it after opening the saved document. The first candidate extends that existing generic contract; no new native calls, reference changes, model flags or tolerances. Additive full run 47903327875 passed 10/10 cases and 225/225 build tests (26.22 s native, 50.43 s host). The eight obsolete cases, wrapper, helper and synthetic inputs are now removed.

## Baseline

S121 promotion run [47895627498](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47895627498) and reused full run [47894340275](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47894340275): 64 cases, three baseline/six full native sessions; actual product 8.83/11.87 s baseline/full; eight standalone diagnostics 8.08/15.51 s; linked 10.19/10.14 s (sums of model wall times, not total parallel savings). Full catalog native 309.81 s. Compare exact focused before/after runs at the same pin and profile before claiming speedup.

## Remaining

- Qualify the actual Latch alone (1 case) on unchanged S121 pin. No artificial model roots or new upstream requirements. Historical linked reuse evidence is retained in Git.
- Compare the focused full before/after evidence without claiming controlled speedup across runners; permanent dev gates after integration.
