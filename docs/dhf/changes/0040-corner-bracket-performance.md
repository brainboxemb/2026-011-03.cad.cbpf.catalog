# Change 0040 — Corner Bracket performance investigation

Issue [#234](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/234), related #10 and rejected #148. The maintainer has requested reconsideration of the Step0014 test cost before continuing with Flex Bench Dog.

## Measured problem

Full S128 run 48261375358: 43.12 s CAD build and verification, 65.82 s total build pipeline. Regression 48261086808: 46.31 s / 64.09 s. The same 35 parameter changes execute in both modes. In full, parameter changes consume 81.49 of 96.02 cumulative worker seconds of edited-state checks (84.9%). The three workers overlap. STEP comparison consumes 3.28 s, face inspection 4.84 worker seconds and ray queries 1.64 worker seconds. Wheel preparation and image retrieval together consume 15.69 s. The December 8 S121 35-state run 48022300280 took 27.68 s CAD; the S121 19-state pilot 48022936594 took 28.79 s and did not shorten the Fillet sequence. Different runners and library pins prevent attribution of the slowdown to a particular change.

## Experiment, not acceptance

- Use current S128/i004 source 1321a7d4eb9f36b74a3676ee290fd1a2d697d653, same three workers and unchanged model and YAML contracts. First run the complete 35-state control. Then on this draft branch only, group the existing requested values into 4 Fillet, 3 Sharp and 4 Chamfer transactions.
- Check every retained state against independent volume, bounds, all 16 cylindrical sections and four cones, and clear bore axes. Keep all eight corner profile checkpoints (nominal-size, changed corner size where applicable, final envelope), nominal checks and STEP comparison. Keep stock thickness and bolt offset in separate transactions to test their distinct contributions to seat position.
- Group A: stock thickness, spacing, Y offset. Group B: bolt offset and four seat-section inputs. Group C: corner size (not Sharp). Group D: both arm lengths and width. Preserve final parameter values. Intermediate states intentionally change; grouped checks cannot prove all former single-input transition behavior.
- Record exact source, runner CPU, durations, edit and query counts. A practical experiment target is CAD time below 25 s and pipeline below 45 s, not a correctness waiver or an approved permanent performance requirement. Compare like runner classes where possible; hosted runners cannot be guaranteed identical.
- Examine failure witnesses (position, radius, depth, corner, envelope, cancellation). A green run alone does not demonstrate equivalent intermediate-state coverage. Do not merge the pilot or reduce the permanent qualification until explicit design acceptance. No new framework, CAD geometry, YAML, reference, dependency, activation or publication changes.

## Status

Control pending. Draft experiment only.

## Separate CAD construction feasibility diagnostic — do not merge

The two-worker profiling run 48268254918 observed 8 to 23 recomputed operations per edit and no cache restores; seat parameters cause 14–16 recomputations, even though only four seats exist. Investigate an alternate direct SolidCraft construction using two exact revolved seat cuts and two linear feature patterns. The radial section is the existing four cylindrical sections and conical frustum, with exact axial endpoints and no overshoot. The sketch plane is XZ at the symbolic lateral offset; the vertical pattern runs in −Z. CBPF S128 explicitly supports unnamed direct revolve cuts and pattern sources (library test_hub75_revolve_native.py). This consumer combination still requires proof.

Use the unchanged 35-state sequence, reference, all geometric expectations, numerical limits and parameter inventory. Change only the diagnostic CAD authoring and explicit command-count witnesses (16 holes → 2 revolves + 2 linear patterns, still zero combine/mirror). This is a different construction method, not approved CB-05 acceptance or an authorization to replace the existing model. Compare independent STEP and every original state; if any check fails, retain failure evidence without weakening geometric limits. Never merge this branch.

First feasibility run [48269160549](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48269160549) passed all 35 geometric edited states and nominal Fillet STEP but failed all three command-count gates: expected solid.pattern.linear (2), observed 0. This was an incorrect diagnostic expectation, not an accepted qualification. Pinned CBPF source [patterns.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/18dfc7c33ce0191dc572619cb4c41fbc374efb17/src/cbpf/backend/solidcraft/translators/patterns.py) explicitly lowers a linear pattern to solid.pattern.rectangular with one direction. Correct only that command name, retain exact count 2 and zero holes/combine/mirror, and rerun. Initial failed run took 18.58 s CAD, 29.65 s pipeline; do not claim this is a successful full qualification.
