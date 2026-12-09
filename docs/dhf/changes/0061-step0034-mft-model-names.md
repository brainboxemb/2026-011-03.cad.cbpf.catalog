# Change 0061 — MFT physical model names

Step0034, #303; reserved on DEV d8069690222f9a09344a9a3803259dc640b8f728; S128.
Maintainer identified a naming defect in the previously accepted corner assembly.

## Objective

Name the actual physical model, not its historical implementation strategy.
Rename MFTRailCornerLengthDriven to MFTRailCornerAssembly, and the
MountingRailLengthDriven class/module to MountingRailM8.

## Acceptance

- Change class and module names, active imports, source metadata, current
  documentation and native definition-name expectations only.
- Preserve model IDs, occurrence labels, parameters, modeling operations,
  independent geometry values, tolerances, references and publication flags.
- Full qualification of both rail cases, bracket, corner assembly and
  Simple MFT assembly; native definition names and linked identity checked.
- Add the naming convention to the model project manual; leave historical
  SCPF and qualification records unchanged. No obsolete class alias.
  External Python imports require migration.
- Resume separate step0033 clamp review after this correction.

## Checkpoints

Reserve change; rename and review live references; exact full qualification;
policy integration and review.

Candidate renames both classes, the reusable rail module, all identified active imports, source metadata and current README. Only definition and parent_definition strings change in the two assembly expectation YAML files. No aliases, geometry or physical expectation changes. Full qualification pending.

Accepted via #304; exact full 48332797472 passed five cases and 47 edits. Permanent runs 48333743424 / 48333764997 / 48333747854 passed. See [final review](../history/reviews/step0034-mft-model-names.md).
