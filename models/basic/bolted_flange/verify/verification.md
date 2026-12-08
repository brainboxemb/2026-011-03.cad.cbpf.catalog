# Bolted Flange — design verification

## Design intent

A single closed, coaxial flange and raised hub with a central through bore
and uniformly spaced through-bolt holes in the flange. The flange sits on
Z=0 and is centered on the Z axis. The eight public inputs define the actual
geometry. These are design verification limits, not manufacturing tolerances.

| Input | Nominal | Edited value |
| --- | ---: | ---: |
| Flange diameter | 100 mm | 110 mm |
| Flange thickness | 10 mm | 12 mm |
| Hub diameter | 44 mm | 48 mm |
| Hub height | 16 mm | 20 mm |
| Central bore diameter | 24 mm | 26 mm |
| Bolt diameter | 9 mm | 10 mm |
| Bolt circle diameter | 70 mm | 76 mm |
| Bolt count | 6 | 8 |

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| BF-01 | Exactly one closed body; XY bounds ±flange radius; Z bounds 0 to flange thickness plus hub height; coordinate error ≤0.0001 mm. | Nominal YAML; every Python edit via measured body. |
| BF-02 | Material volume equals the independent annular formula below, absolute error ≤0.01 mm³. Nominal 87289.15187999241 mm³. | Nominal YAML; every Python edit. |
| BF-03 | Coaxial central bore spans the entire height, hub wall spans thickness to total height and flange wall spans 0 to thickness; radii equal half the respective diameter. Bore axis is clear in both directions. Existing cylindrical-wall verifier applies 0.0001 mm geometry tolerance and its derived area/centroid checks. | Nominal and every Python edit. |
| BF-04 | Exactly the requested bolt pattern at evenly spaced XY centers on the requested circle, starting on +X; each bolt bore has the specified radius, spans the flange thickness and has a clear through axis. Existing hole-center and wall checks use 0.0001 mm geometry tolerance. | Nominal and every Python edit. |
| BF-05 | Eight named native user parameters retain the specified values and units across each edit; no rejected native edit. | Nominal parameter table and existing native probe. |
| BF-06 | Retain historical nominal witnesses: two cylinder commands, two hole commands, one circular pattern. These are implementation witnesses, not a substitute for BF-01–05. | Nominal YAML. |

The independent volume is π × ((R_flange² − R_bore² − n × R_bolt²) ×
flange_thickness + (R_hub² − R_bore²) × hub_height). It subtracts the
central bore from both coaxial sections and the bolt bores only from the
flange. The bolt centers are (R_circle cos(2πi/n), R_circle sin(2πi/n)).
This analytic oracle uses the design dimensions, not model source imports
or measured candidate geometry. Its domain is the specified tested states:
non-overlapping bores within the flange, outside the hub, with positive
material thickness and radii. It is not a proof for arbitrary input ranges.

## Edit coverage and execution

- Nominal: [model.expected.yml](model.expected.yml) is the executable
  source of nominal expectations, parameter values and tolerances.
- Cumulative: [model.verify.py](model.verify.py) changes thickness, hub
  height, bolt circle, bolt count, bolt diameter, central bore diameter,
  hub diameter and flange diameter, in that order. Each state retains the
  previous edits; BF-01–05 are checked after every native transaction.
  This exercises dependent geometry under combined changes.
- Independent: seven further tests change each input other than flange
  thickness individually from the saved nominal baseline. This isolates
  individual parameter effects from the cumulative sequence. The first
  cumulative edit already isolates flange thickness. Together these are
  eight test functions and 15 native edit transactions.
- The probe resets and opens the saved nominal document at the start of
  each independent test or sequence. It checks the parameter table before
  and after each edit. The current Python checks do not save and reopen
  every edited state; do not infer edited-state persistence from the
  historical note. Full and focused modes execute the current Python checks;
  baseline checks the nominal expectations.

The 0.0001 mm and 0.01 mm³ values are inherited accepted numeric verification
tolerances. No original tolerance derivation is available in the retained
note; the pilot does not invent one or change them.

## Historical evidence

The original Step0058/Step0062 qualification note is retained unchanged in
[historical model record](../../../../docs/dhf/history/design/bolted-flange-pre-i002.md).
It describes older test scope and upstream fixes, not current test execution.
Current runner and gate semantics: [catalog verification guide](../../../../docs/verification.md).
