# Step0021 — Latch verification specification

Accepted on DEV on 2026-12-09. Issue #266, Change 0048, PR #267.

## Result

The fixed latch product retains eight closed bodies in three functional
groups, Base (3), Handle (2) and Bail (3). The specification identifies
each body's independent world bounds, volume, group frame, material,
sheet development and the saved nominal reopen. The four sheet
definition bodies are checked at baseline and reopen; the handle and
bail have count checks, not complete independent developed cutout
coordinate checks. The eight-body independent production STEP is unchanged.

All four retained reference blobs match and all 15 relative links
in the updated documents resolve. The README no longer points to
retired artificial part or linked-instance test roots. CAD, expected YAML,
tolerances, reference bytes, dependency and process flags are unchanged.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Full | cc803999 / [48287888461](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287888461) | Passed, eight bodies, three groups, four sheet bodies before and after reopen, eight-body STEP | 10.56 s | 25.32 s | 33 s |
| Merge policy | [48288066818](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288066818) | Passed | — | — | — |
| DEV build | [48288100428](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288100428) | Passed | — | — | — |
| DEV qualification | [48288116949](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288116949) | Passed | — | — | — |
| Branch cleanup | [48288104213](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288104213) | Passed | — | — | — |

CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
Exact full head cc803999f6d82f9ee0e1171da03ae6e744c811ae and merged DEV
c7c7052c3e30087a3b64bba79619c4d2b09ea1b8 have identical Git tree
56d5a961828500e82513e0332504dbf4efe64735.

## Work review and limits

Issue opened 11:03:55 UTC, draft PR 11:05:51, full passed 11:06:31,
merged 11:07:05; all permanent gates passed by 11:07:53.
Elapsed 3 min 58 s including CI; active labor not measured separately.
No failed qualification or repeat run. EPYC 9V74, one worker:
model creation 5.08 s, reference comparison phase 2.65 s.
No performance improvement claimed. Markdown-only CI overhead
remains tracked by #259.

The latch is fixed geometry without editable inputs, moving joints,
load, physical fit or fatigue proof. No artificial edit or extra
qualification roots introduced. Process remains disabled and
publication frozen. Next owner: Latch Hook.
