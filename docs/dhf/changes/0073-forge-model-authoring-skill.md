# Change 0073 — Forge model-authoring skill

Issue [#332](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/332), related #133, #329–#331.

## Objective and scope
Require a CAD-specific authoring workflow before creating, modifying or reviewing model code. Add a repository-local skill and make it mandatory in AGENTS.md. Use the actual pinned CBPF authoring guide and public API contracts, not assumed Python or backend semantics. This is a documentation-only governance improvement; no new model milestone, dependency, geometry, test, qualification or publication changes.

## Checkpoints and acceptance
- [ ] Read the live catalog guidance and the library's model-authoring guide and developer context; identify the authoritative reference for the catalog pin.
- [ ] Add a discoverable SKILL.md with the maintainer's five-step workflow, concrete modeling examples, parameter and placement review, and explicit upstream-gap handling. Distinguish source readability and intent from measured geometry.
- [ ] Link the skill from AGENTS.md before any model design, review or edit; require explicit file reading even if the agent has no automatic skill discovery. Preserve existing governance and qualification rules.
- [ ] Review links, examples and the actual diff; run applicable documentation checks. Use the established PR integration policy. No changes to model or reference bytes.

## Status
Reserved on the work branch; implementation and acceptance pending.
