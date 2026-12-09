# Change 0073 — Forge model-authoring skill

Issue [#332](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/332), related #133, #329–#331.

## Objective and scope
Require a CAD-specific authoring workflow before creating, modifying or reviewing model code. Add a repository-local skill and make it mandatory in AGENTS.md. Use the actual pinned CBPF authoring guide and public API contracts, not assumed Python or backend semantics. This is a documentation-only governance improvement; no new model milestone, dependency, geometry, test, qualification or publication changes.

## Checkpoints and acceptance
- [x] Read the live catalog guidance and the library's model-authoring guide and developer context; identify the authoritative reference for the catalog pin.
- [x] Add a discoverable SKILL.md with the maintainer's five-step workflow, concrete modeling examples, parameter and placement review, and explicit upstream-gap handling. Distinguish source readability and intent from measured geometry.
- [x] Link the skill from AGENTS.md before any model design, review or edit; require explicit file reading even if the agent has no automatic skill discovery. Preserve existing governance and qualification rules.
- [x] Review links, examples and the actual diff; run applicable documentation checks. Use the established PR integration policy. No changes to model or reference bytes.

## Status
Skill and mandatory entry created on docs/332-forge-authoring-skill. The catalog currently pins S128 (`18dfc7c33ce0191dc572619cb4c41fbc374efb17`); read its model-authoring guide and sketch/revolve API records directly. The generated developer context currently describes S136, so it is not evidence for the S128 pin. No CAD model sources, expectations or references changed.

Accepted on DEV on 2026-12-09 via PR #333. Exact-head run 48383974038 passed; merged revision `57397e55ee2d367020b21d6bf7e68f3add1a22c0`. Permanent DEV CI 48385863641, independent qualification 48385883578 and branch cleanup 48385868633 passed. Documentation-only; no CAD model selected. Parked model owners are not additional permanent CAD runs.
