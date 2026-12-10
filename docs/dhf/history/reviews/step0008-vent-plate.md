# Step0008 — Vent Plate verification specification and coverage

Accepted on DEV on 2026-12-09. Issue #205, Change 0030, PR #206.

## Result

The specification follows the accepted Bolted Flange structure. All 19
relative links resolve. CAD source, twelve inputs, original twelve edits
and numerical limits are unchanged.

The four rounded corners are now checked directly at nominal and edited
dimensions. The opening coordinate/multiplicity and volume checks are
retained. Added three independent edits (length, width and corner radius)
and one combined edit of all twelve inputs. The full model group performs
16 edits, regression one. Independent calculation confirms the selected
openings stay separated and inside the rounded plate in all tested states.
Nominal volume 32,132.247719318984 mm³; combined 63,924.95559215388 mm³.

## Acceptance

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 2eefee5d / [48245784797](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245784797) | 1 variant, 1 edit, passed | 1.50 | 21.40 |
| Full | faf98ab1 / [48245931223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245931223) | 1 variant, 16 edits, passed | 2.46 | 20.19 |
| DEV build | e1f2ae4a / [48246073381](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246073381) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | e1f2ae4a / [48246085988](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246085988) | 32 Pages module tests passed; no active affected model | — | — |

Candidate and merged tree: f2fa5b4c2d72be45eca66030087d2ca78f0a0507.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft
0.57.0 / v0.3.13. Vent Plate remains process-disabled on DEV; only
Bolted Flange is active. Permanent checks are not additional Vent Plate
geometry evidence.

## Work review

The implementation PR opened at 06:41:44 UTC. Regression passed at
06:42:16 and full verification at 06:43:21. Governed merge completed
at 06:43:56; both permanent gates passed by 06:44:27. No failed
qualification runs or adjusted tolerances. An unnecessary connector
lookup of a nonexistent comparison module returned 404; the correct
reference-verification file was read. Active labor was not measured.
The elapsed interval includes automated checks and review.

## Remaining work

Separate X/Y coordinate lists do not establish the connectivity of
all opening walls. There is no separate rectangular opening clear-ray
or wall-depth assertion. Input ranges, count boundaries and edited-state
persistence remain unqualified. No independent STEP comparison is
specified. No infrastructure or publication changes. Sample Plate is next.


## Source authoring follow-up — 2026-12-09

Change 0082 / #344 names the actual source cut for the rectangular pattern. All 16 edits and nominal reopen passed in 48394683576.
