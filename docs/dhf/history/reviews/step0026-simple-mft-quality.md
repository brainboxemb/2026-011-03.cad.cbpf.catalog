# Step0026 — Simple MFT worktop source quality

Accepted on DEV on 2026-12-09. Issue #281, Change 0053, PR #282.

## Result

| Review aspect | Outcome |
| --- | --- |
| Geometry | 805 × 555 × 18 mm nominal, six editable dimensions, 51 finished round holes and eight slots. No reference, dimensional or topology change. |
| CBPF construction | Existing native 9 × 7 pattern, 59 selected initial cut profiles, diagonal pattern and three mirrors, two through cuts and corner chamfer preserved. |
| Source quality | Build delegates to private dog-hole and clamp-slot cuts; typed MDF belongs to the standalone consumer, as in the assembly. Legacy material/appearance constructor fields removed: external callers should select presentation through with_material/with_appearance. |
| Verification | Existing nominal contract, independent profile-prism comparison, seven component edits, four actual assembly edits and ten native command-count assertions passed. Corrected metadata and illustrative SVG to 51 circles and eight slots; static enumeration confirmed all 51 grid centers. |

The distinction is important: four of the 63 initial grid positions are omitted, and the slots absorb eight of the remaining 59 circles. The 59 count is a first-cut profile count, not the finished hole count. Photo-derived pitch and slot dimensions remain estimates; no underside mounting-hole or manufacturer-fit claim. The illustrative SVG is not a STEP reference and no independent STEP or YAML/test contract changed.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline |
| --- | --- | --- | ---: | ---: |
| Full | 618c646a / [48311180989](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48311180989) | Two owners, 11 edits, all passed | 68.83 s | 80.24 s |
| DEV primary | [48311597123](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48311597123) | Passed; parked model scope | — | — |
| DEV qualification | [48311615283](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48311615283) | Passed; parked model scope | — | — |
| Cleanup | [48311601484](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48311601484) | Passed | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0. Qualified head 618c646a6070b535703764776508f2218f3ccd4a and merged DEV 631267fdff9088356113b7b964041877ad74a020 have identical tree 90cb345f89be34950e3c0134cc0dd91f0387ac5b.

## Performance and limits

Standalone worktop 27.44 s (seven edits), assembly 68.33 s (four edits); two parallel workers. Eleven parameter changes total 36.61 worker seconds, two STEP imports 7.56 s, 42 face RPCs 4.77 s, 9 ray RPCs 1.89 s. Runtime preparation 8.59 s. No speedup claim: the assembly is still the dominant worker, with a different CPU and selection from the prior rail gate. Retain all independent geometry checks.

Issue opened 13:19:07 UTC, candidate PR 13:20:20, full completed 13:22:00, merge 13:22:35, permanent qualification completed 13:23:16 and cleanup 13:23:21. Elapsed 4 min 14 s to cleanup; active labor not measured independently. Single full run, no failed qualification or rerun. An unused branch named issue/undefined-simple-mft-quality was accidentally created at the original DEV base when reading the issue number. No commits were added to it; connector does not expose branch deletion. Correct issue/281-simple-mft-quality was used for all work and merged normally.

Next review: actual Simple MFT assembly source, shared owner interfaces and independent verification efficiency. No activation, pin or publication change.
