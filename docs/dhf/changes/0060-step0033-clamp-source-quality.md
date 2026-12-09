# Change 0060 — Free tube clamp source quality

Step0033, #302, #133 A03/A11. Resume after step0034 and the M8 experiment; The M8 automatic suppression qualification remains separate (#305); CBPF #803 was withdrawn.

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

Status: the two component classes have been refactored; exact-head qualification pending. The existing independent verification is unchanged.
