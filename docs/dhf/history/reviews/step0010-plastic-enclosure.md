# Step0010 — Plastic Enclosure verification specification and test selection

Accepted on DEV on 2026-12-09. Issue #211, Change 0032, PR #212.

## Result

The specification follows the accepted Bolted Flange structure. All 20
relative links resolve. CAD source, four inputs, numerical limits,
nominal STEP and accepted literal XY positions are unchanged.

The eight existing YAML edit/restore rows are represented by one Python
sequence using the same body, parameter, cylinder, hole-centre and
plane checks. The independent shell/lip/feature formula reproduces every
old expected volume exactly, and the original plane intervals, bounds
and cylinder intervals are retained. The former single-body runner did
not save/reopen edited states; its edited persistence branch applies to
assemblies only. No persistence check is removed.

The new combined edit changes all four dimensions together. The full
group performs nine edits; regression one. Expected nominal volume
24,697.81851564578 mm³, combined 39,177.818515645784 mm³.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | aa47439f / [48247729296](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247729296) | 1 variant, 1 edit, STEP passed | 9.17 | 27.51 |
| Full | 12ead79a / [48247888219](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247888219) | 1 variant, 9 edits, STEP passed | 10.85 | 26.70 |
| DEV build | f4192911 / [48248040132](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48248040132) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | f4192911 / [48248051692](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48248051692) | 32 Pages module tests passed; no active affected model | — | — |

Candidate and merged tree: f54bfc114fbef7eca8b8371d744c7c5e2f7ca012.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Reference STEP blob 6c3474b65b3d9c53359abd4927536806415b256d
is unchanged. Only Bolted Flange remains active on DEV; permanent checks
are not additional enclosure geometry evidence.

## Work review

The implementation PR opened at 06:56:09 UTC. Regression passed at
06:56:48, full verification at 06:57:57. The governed merge completed
at 06:58:30. Both permanent gates passed. No failed qualification runs,
changed tolerances or shared framework changes. Active labor was not
measured; elapsed intervals include automated CI. An initial lookup of
a nonexistent model.verify.py confirmed that the legacy tests were
YAML-only; the actual source tree and runner were then inspected before
migration.

## Remaining work

Upstream associative XY placement #210 remains deferred; no change to
the accepted design behavior. Edited-state persistence, arbitrary input
ranges and complete edited STEP equivalence remain unqualified. The
boss wall and snap plane checks are retained, but do not independently
prove every feature shape. Plastic Enclosure Pi is next.
