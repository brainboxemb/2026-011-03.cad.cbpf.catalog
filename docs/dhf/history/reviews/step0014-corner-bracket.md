# Step0014 — Corner Bracket verification specification

Accepted on DEV on 2026-12-09. Issue #226, Change 0037, PR #227.

## Result

Sharp, Fillet and Chamfer retain CB-01–CB-06, all 35 parameter edits,
all existing geometry checks and the independent Fillet production STEP.
The verification specification explains nominal dimensions, the ordered
edit sequence, the seat and corner geometry, test methods and limits.
The reference README lists and links the one retained STEP file.
All 21 relative document links resolve.

The shared Python tests now use the nominal inputs, volume and comparison
limits from the existing YAML for each variant, following Change 0038.
The independent volume formula uses the nominal volume of that variant
and the change in corner material. An arithmetic comparison against the
previous sharp-baseline formula gave zero difference at double precision
for all 35 states. Sharp retains a fixed 4 mm profile sampling datum,
not an editable parameter. No new test interface or model code is required.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) | CI job (s) |
| --- | --- | --- | ---: | ---: | ---: |
| Initial regression | 28fc97c7 / [48257451279](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257451279) | Passed, 35 edits | 45.90 | 60.82 | — |
| Initial full | e661499d / [48257737814](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257737814) | Passed, 35 edits | 46.07 | 63.48 | 76 |
| Regression after YAML reuse | ee929952 / [48261086808](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261086808) | Passed, 35 edits and STEP | 46.31 | 64.09 | 76 |
| Final full | a248bbb7 / [48261375358](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261375358) | Passed, 35 edits and STEP | 43.12 | 65.82 | 78 |
| DEV build | 7d8785f3 / [48261686425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261686425) | Passed | — | — | — |
| DEV qualification | 7d8785f3 / [48261706612](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261706612) | Passed; no affected active model | — | — | — |

The final full run checked 12 Fillet, 11 Sharp and 12 Chamfer
parameter edits. All three Python tests passed, including eight inner
corner profile checkpoints. Final expected volumes are 39741.86092597416,
39601.56626290626 and 39927.64538498802 mm³ respectively.

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Candidate a248bbb76723c3c90a529d9bee09458206596b72
and merged revision 7d8785f39bd355837e53734acd3d602c0c7106ed have identical file paths and blob IDs.
The independent STEP remains cb81b2c38c4b41e1f157286b97285809602c8407.
All three expected YAML files and owner CI configuration are unchanged.
Merge policy [48261662326](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261662326)
and branch cleanup [48261691144](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261691144)
passed.

## Work review

The initial PR was opened at 08:04:17 UTC; the initial full run passed at
08:07:32 UTC. Work was then paused for the basic-model expectation reuse
change. The maintainer requested resumption at 08:26:08 UTC. The branch
was synchronized with DEV, preserving Change 0038 and its index. The
first resumed candidate was submitted at 08:28:00; regression completed
at 08:29:20; final full completed at 08:31:15. The governed merge occurred
at 08:31:41 and both permanent gates were complete at 08:32:17.
Elapsed resumed work through permanent acceptance: 6 min 09 s; active
labor was not separately measured. No failed qualification. The two
initial runs were repeated because the requested test implementation
changed, not simply to refresh evidence. Both variants of the volume
calculation were compared while CI ran; the next owner was inspected
without changing it. The requested 30-minute block is not fully used
because this step is complete after its retrospective is integrated.
No controlled performance improvement is claimed.

## Remaining work

Seven inputs have nominal evidence only. The cumulative sequence does
not prove each parameter independently over its entire range, or save
and reopen of edited states. Three profile samples do not establish the
whole corner surface. The Fillet STEP comparison covers nominal
geometry only. PR #148's 19-edit experiment was rejected because it
does not observe intermediate variant-specific states; no test reduction
is justified. Corner Bracket remains process-disabled. Permanent DEV
acceptance does not provide an additional Corner Bracket geometry run.
Publication remains frozen. Next proposed owner: Flex Bench Dog
(step0015); reuse nominal YAML, preserve five edit/restore pairs,
the Installed switch and its saved-document check, and document the
three retained reference files.

## Follow-up — Change 0040, approved seat construction

The maintainer approved the revolved seat and linear pattern construction on
2026-12-09 at 09:46 UTC. Accepted through [PR #240](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/240),
DEV revision `81182fb0660cab4a15ec3de39dbcc522937d5f5c` at 09:53:11 UTC.
The independent geometry, all tolerances and reference blobs are unchanged.
CB-05 now specifies the editable dimensions; the eight command-count
assertions per variant separately check the approved construction. One cut
and one pattern per arm replace sixteen separate drilling operations.
All 35 original edits remain; six diameter edits and three edited reopens
are now included in the recurring checks.

| Evidence | Scope and result | CAD build and verification | Total pipeline | CI job |
| --- | --- | ---: | ---: | ---: |
| [48274724336](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48274724336) | Regression, 3 bracket variants, 41 edits, 6 Python tests, 3 reopens, Fillet STEP; passed | 16.80 s | 30.15 s | 42 s |
| [48274984974](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48274984974) | Full, 3 bracket variants and 2 assemblies, 93 edits, 3 STEP comparisons; passed | 61.65 s | 74.82 s | 98 s |
| [48275346696](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48275346696) | Governed merge; passed | — | — | — |
| [48275379222](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48275379222) | Permanent DEV build; passed | — | — | — |
| [48275395729](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48275395729) | Permanent DEV qualification; pages module, no active affected model; passed | — | — | — |
| [48275383483](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48275383483) | Branch cleanup; passed | — | — | — |

The exact full acceptance head `c424fb8574da458882433cc5cae477862bae7c75`
and merged DEV have identical file inventories and blob IDs. The full
run includes both Wood LED Display assemblies and must not be interpreted
as the isolated bracket time. Same-host experimental model time fell from
75.50 to 29.74 s (60.6%); 594 to 246 recomputed operations, 0 to 25 restores.
See [Change 0040](../../changes/0040-corner-bracket-performance.md) for all
diagnostics and their limitations. The grouped-only alternative was rejected;
the actual swapped-clearance defect demonstrated why independent transitions matter.
Automatic hole callouts and machining-feature metadata are not verified.
Five dimensional inputs have nominal-only evidence. No shared runner,
dependency, activation or publication changes. Diagnostic PR #238 closed
without merge.

Request at 09:46:01 UTC; permanent gates complete by 09:53:45 UTC
(7 min 44 s elapsed, including CI; active labor not separately measured).
Both acceptance CAD runs passed on the first attempt. One attempt to read
CI logs used the wrong connector argument and was corrected without rerunning
CI. A lookup of a nonexistent page.md was also unnecessary. Further component
review resumes after this retrospective; do not infer a 30-minute work duration.

## Follow-up — Change 0118, principal-axis direction

Accepted 2026-12-10 through #389, exact head `24becc61a97f327c817cb6f2a40b388ef1cc0965`, DEV `3bd882503bc16ebae430b8fdf0858568b794f196`. Full 48570953028 passed all five variants, 93 edits, 32 named checks and three independent STEP comparisons (95.06 s CAD / 107.18 s pipeline). Permanent build 48572175465, qualification 48572196185 and cleanup 48572181863 passed. This changes only the direction to Axis.X, not the offset axis origin or geometry. No controlled performance gain claimed. The maintainer clarified that the positioned sketch should establish the axis origin; CBPF #840 was updated and catalog #331 remains open. See [Change 0118](../../changes/0118-corner-bracket-principal-axis.md).
