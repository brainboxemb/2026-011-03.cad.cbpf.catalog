# Change 0091 — Wood display and Corner Bracket module naming

Issue #351. Continue accepted snake_case reusable Python module naming.

## Scope

Rename the six V1/V2 assembly, material and part modules and CornerBracket.py. Change only module imports, qualified module references and live source links. Keep physical class names, model IDs, owner directories, design parameters, independent references and qualification policy unchanged. Do not retain duplicate aliases. Keep the two cabinet designs independent.

## Acceptance

Follow the mandatory Forge model-authoring skill and S128 guide. Review actual imports and owner verification: CB-01–06 across three variants, V1-01–08, V2-01–08. All five full cases must retain existing edit, persistence, geometry, material, assembly and reference checks. No change to process flags or toolchain pins. Record Linux results separately from untested Windows compatibility.

## Status

Seven modules renamed atomically, five retaining exact blobs and two assembly modules changing module references only. Five entrypoints, three metadata files and one verification source link updated. Full five-case qualification passed in PR #356 (run 48505618327; CAD build and verification 63.30 s, total build pipeline 74.91 s). Integrated DEV 1bd42ea4cb39859289e90b0ccc80edd8e348719f; permanent CI 48506916628, qualification 48506930830 and cleanup 48506920983 passed. Windows execution remains unverified.
