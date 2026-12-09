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

Control [48265920374](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48265920374) passed at `03d725dabc8b3e93d914f68cc4a18445f39a9a67`: 35 edits, 49.27 s CAD build and verification, 60.56 s total build pipeline, 70 s CI job; AMD EPYC 7763, three workers, six SolidCraft process starts. Runtime preparation is now parallel: 8.33 s elapsed, including 8.24 s wheel and 8.27 s image retrieval. Parameter changes consumed 93.06 of 110.23 cumulative edited-state worker seconds. Prior S128 full-catalog run 48137218892 already recorded Fillet 44.66 s on EPYC 7763, before Step0014.

An arithmetic witness experiment checked the independent observables for each grouped state: all 35 per-variant single-input stuck-at-nominal faults are detectable, and a doubled stock-thickness contribution with ignored bolt offset is detectable because the changes occur separately. A deliberately conditional spacing error (spacing ignored only when stock thickness remains nominal) is detected by the original sequence but not the grouped sequence. These are analytical witnesses, not injected CAD faults or proof of equivalent coverage.

The 11-state candidate [48266257743](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48266257743) passed at `98bfc65c95f135d48b691f277b55df3d96cfd2cf`: 23.54 s CAD build and verification, 35.52 s total pipeline, 48 s CI job, AMD EPYC 7763. The 35-state control used the same CPU model, software pins and worker count, but a separate hosted machine. Observed reductions: 52.2% CAD elapsed, 41.3% pipeline elapsed and 31.4% CI job. The 11 parameter transactions consumed 27.90 worker seconds (2.54 s per call versus 2.66 s in the control); this is fewer recomputations, not a faster CAD engine. All nominal checks, Fillet STEP and eight inner-corner checkpoints passed.

## Second pilot — 14 states

Preserve the exact first historical state (only bolt spacing changes, while stock thickness and bolt offset remain nominal) in all three variants. This directly covers the conditional spacing error missed by the 11-state pilot. Next change stock thickness and lateral offset, then offset and screw-seat dimensions, then corner size where applicable, then envelope. This remains a cumulative grouped regression candidate, not equivalent to all 35 intermediate states. No new expectations or geometry. All eight profile checks retained. Measure the cost of the three additional recomputations and compare against the original and 11-state runs. Draft only; no permanent reduction.

Also compare the original 35-state sequence with one worker on an isolated diagnostic branch, to determine whether scheduling or CPU contention can improve time without reducing test scope. Do not change global DEV worker settings.

14-state candidate [48267734640](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48267734640) passed at `f675e93b7d049428143feb2edfde85ed129e41ac`: 18.79 s CAD, 29.69 s pipeline, 49 s CI, 14 changes and all three variants/STEP. CPU Intel Xeon 6975P-C, unlike the EPYC control and 11-state pilot; the apparently lower CAD time despite extra changes is not evidence that more edits are faster.

## Third pilot — distinguish the two clearance inputs without extra states

Bolt and head clearance have the same nominal 0.4 mm and changed 0.5 mm. Changing them together conceals a swap of the two CAD parameter bindings, even with exact geometric inspection. Move bolt clearance to the preceding stock-thickness/lateral-offset group, leaving head clearance in the next group. The first spacing-only checkpoint and independent stock-thickness/bolt-offset changes remain. Five Fillet, four Sharp, five Chamfer states; final state, eight profile checkpoints, nominal geometry and STEP stay the same. This targets a specific credible missing failure witness without adding another transaction. An intentionally defective CAD source will be used only in an independent never-merge diagnostic branch to compare these two groupings. No product source change on this branch.
