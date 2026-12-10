# Change 0088 — Model module naming: Latch family

Issue #351, source audit #133. First coherent filename migration.

## Objective

Establish one rule for reusable flat Python modules: lowercase snake_case.
Preserve physical class, definition, occurrence and parameter names. The
existing model.py and named variant entrypoints remain unchanged.

## Scope

Rename Latch.py to latch.py and LatchHook.py to latch_hook.py in their
respective owners. Update imports and live source links; preserve the
geometry modules byte for byte, references and verification criteria.
Do not rewrite historical records. Owner directory changes and acronym
normalization of physical class names are outside this first migration.

Read AGENTS.md, the Forge authoring skill, pinned S128 model-authoring guide,
the Latch and Latch Hook entrypoints and verification specifications.
The guide permits ordinary imports from unique configured flat module
names. No modeling API or construction changes are needed.

## Acceptance

Check the flat import inventory for case-folded collisions and declared
consumer dependencies. Change filenames and imports together in one Git
tree; no alias modules or duplicate files. Run full Latch LA-01–LA-05 and
Latch Hook LH-01–LH-05, including retained STEP and nominal reopens. Keep
original definitions, geometry, material and sheet checks. Record Linux
qualification separately from Windows compatibility; do not claim a
Windows run from Git path inspection alone.

## Status

Implemented the two module renames in one Git tree, preserving the original geometry blob IDs and updating the two entrypoints and Latch live source metadata/README. Static inspection of all 98 maintained CBPF Python files found only those two direct imports. Case-folded flat-root inventory has no conflicting destination module. Mandatory source guidance now defines lowercase snake_case module filenames. Full qualification passed (PR #353, run 48502237531); permanent DEV CI 48502439774, qualification 48502458670 and cleanup 48502443468 passed. Historical paths and owner directory names are unchanged.
