# Change 0150 — Write readable change reports

## Goal

Make change reports understandable to an engineer who has not read the code.
The reader should quickly see what changes, why it changes and how it is tested.

## Change

Add a mandatory authoring skill and link it from AGENTS.md and the change
index. Include a short structure, writing rules, a worked example and a
review checklist. Keep the existing change-first and evidence requirements.

## Checks

| Check | Expected result |
| --- | --- |
| Skill | Contains a reusable structure, example and review checklist. |
| Entry points | AGENTS.md and the change index link to the skill. |
| Readability | An engineer can identify the goal, change and checks without reading source code. |
| Scope | Documentation only; no CAD, CI or publication code changes. |

## Status

Skill written and linked from the two required entry points. Review and integration pending. The existing Change 0149 will be reviewed separately using this skill.
Keep this change separate from the ongoing TEST publication activation.

## References

Issue #441.
