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

## Paired benchmark on one hosted runner — never merge

Use existing qualification-only variant mechanism to run the original three hole-based variants and three corresponding revolve/pattern diagnostic variants in the same CI job, same CPU, same exact toolchain, one serial worker and one persistent pair of SolidCraft processes. Each of six variants runs the original full 35-state suite across its own three-variant family, with identical geometric acceptance and matching command contracts. Two Fillet STEP comparisons. Profile all 70 edit states with the existing temporary observation helper. Compare per-family cumulative CAD/model time and recomputation counters; this is a serial, same-host comparison, not the production three-worker wall time. Alternating original/diagnostic variants limits, but does not eliminate, order/warm-cache effects. Extra variants are diagnostic, not products. No publication or merge.
