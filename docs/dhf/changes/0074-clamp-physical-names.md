# Change 0074 — HUB75 clamp physical names

Issue #330; source review #133; follow-up to accepted step0033 / Change 0060. No new functional step for this naming correction.

## Design intent

Two physical clamps attach a round tube to the display frame: a female receiving slot and a male protruding dovetail. They share the same 270-degree open ring. Free is the unstressed manufactured shape, not a physical part identity. Installed deformation remains unqualified and out of scope.

## Scope

Rename the three geometry classes and their reusable module files to Hub75TubeClampFemale, Hub75TubeClampMale and Hub75TubeClampGeometry. Update entrypoints, catalog source links, actual assembly imports and definition-name expectations. Preserve existing variant IDs, occurrence labels, parameters, geometry, material, independent references, tolerances, activation and the exact S128 pin.

Read the mandatory Forge model-authoring skill, pinned model-authoring.md and relevant component, sketch, slot and feature contracts. Retain the accepted four-arc ring because CBPF #791 documents an edit defect in the more direct curved-slot operation. Do not mix that correction or the open semantic edge gap into this naming change.

## Acceptance

- Source review: no old active names or module imports in affected owner/consumer files; source links resolve. Historical records remain immutable.
- Both Free variants: full TC-01–TC-05 including four parameter edits each and both independent STEP comparisons.
- Full two-panel display frame owner, including rail, receiver, patterned qualification cases and standard representation; keep body/occurrence counts, placement and independent geometry checks. Only expected definition names may change.
- Exact-head CI before governed merge; permanent DEV checks afterward. Do not activate parked owners or publish.

## Status

Implemented the class and module renames, entrypoint imports, catalog source links, frame imports and the 32 expected definition names in the four rail/receiver assembly cases. The standard frame has no clamps. Checked all final assembly/subassembly dependency declarations; only the two-panel display frame declares the clamp owner as a dependency. Existing ring, dovetail, receiving slot and finishing geometry are unchanged. Full work-branch qualification selects both owners (seven CAD cases).

Accepted on DEV on 2026-12-09 via PR #334. Exact-head run 48386452506 passed; merged revision `8997848dc978d40c8cd4377e20cfdaf40c7e1b7e`. Permanent DEV CI 48387081365, independent qualification 48387101614 and branch cleanup 48387084827 passed. Seven CAD cases and eight saved edits passed. CAD build and verification 96.62 s; total build pipeline 108.89 s. Parked model owners are not additional permanent CAD runs.
