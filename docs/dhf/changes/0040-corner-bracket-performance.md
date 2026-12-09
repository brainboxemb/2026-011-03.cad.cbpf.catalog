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

## Diagnostic serial control

Same 35 edit sequence and exact S128/i004 input as the three-worker control; only temporary root worker count and work branch selection change. Measure whether CPU contention makes serial execution preferable. Never merge this diagnostic branch. No permanent scope or runtime change.

Serial control [48267808316](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48267808316) passed: 72.64 s CAD, 82.90 s pipeline, 92 s job. Same EPYC 7763 CPU class as 3-worker control (separate machine). 35 parameter changes took 47.94 worker seconds, 1.37 s/call versus 2.66 s/call with three workers. Serial uses two SolidCraft process starts rather than six but elapsed CAD time increases by 47.4%. This suggests contention is substantial, but serial is not a wall-time improvement.

## Two-worker diagnostic

Retain 35 changes and all assertions. Temporarily select two workers. Log elapsed time to each measured state (first includes opening the baseline; all include parameter readback and measurement) and SolidCraft response counters for recomputed/restored features. Do not treat these times as kernel-only or the counters as per-feature timings. No shared runner or model geometry change. Compare total wall time and inspect the slowest states. Never merge this diagnostic branch.
