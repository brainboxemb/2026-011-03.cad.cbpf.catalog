# Change 0060 — Free tube clamp source quality

Step0033, #302, #133 A03/A11. Resumed after step0034 and the M8 experiment. The M8 automatic suppression qualification remains separate (#305); CBPF #803 was withdrawn.

## Objective and limits

Make the female receiving slot and male dovetail construction readable at the build entry point. Extract model-local methods for the rounded back, slot cut, entry chamfer, dovetail and flank corrections. Preserve all dimensions, expression dependencies, feature order, names, selection points and public parameters. No new generic helper, geometry change, pin update, tolerance change, activation or publication.

The four-arc ring remains unchanged pending CBPF #791; the three numeric entry-edge picks remain unchanged pending CBPF #752. Do not bypass these public API limitations.

## Checkpoints

1. Read the actual current component sources, model verification and declared consumer cases.
2. Refactor only the two component classes; keep independent reference and verification files byte-identical.
3. Review the diff for equivalent expressions and operation sequence.
4. Full exact-head qualification of both Free clamps and all five declared two-panel Display Frame cases (including both patterned qualification entries).
5. Integrate only through /merge after all required checks; inspect permanent DEV gates before retrospective.

## Acceptance

Both existing independent STEP contracts, all eight clamp saved edits and cap checks, and all five existing consumer cases pass unchanged. No altered reference blobs, limits, parameters or native operation counts. Record exact-head and permanent evidence before marking accepted.

Status: accepted via PR #308 on DEV 85590db2. Exact full run 48337787988 passed all seven cases and eight clamp edits. Permanent DEV build, impacted qualification and branch cleanup passed (48338389841, 48338418189, 48338394273); no CAD owners were selected by the permanent gates under the existing process:false policy. See [final review](../history/reviews/step0033-clamp-source-quality.md).
