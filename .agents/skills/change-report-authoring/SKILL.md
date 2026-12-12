---
name: change-report-authoring
description: Write and review readable, change-first engineering reports for model, software, CI and documentation changes. Read before creating or editing any numbered change record.
---

# Change report authoring

A change report explains a proposed change to an engineer who has not
read the implementation. The reader must understand what will change,
why it matters and how to check it.

## 1. Writing rules

- Write in plain engineering English. Use short sentences and familiar
  engineering terms. Explain necessary project-specific terms once.
- Start with the problem or goal, not issue numbers, commit hashes,
  approval dates, branch history or implementation details.
- Explain the current situation and the intended situation. State the
  actual change, not just its name.
- Use numbered headings and short paragraphs. Use a table for several
  comparable changes or acceptance checks. Split unrelated ideas.
- Describe behavior before naming its implementation. Name the relevant
  file, API or command when that helps the reader verify the change.
- Avoid abstract terms, long lists of safeguards in a single sentence,
  repeated requirements and unexplained abbreviations.
- Keep traceability in one short reference section. Link evidence
  instead of copying entire logs or repeating commit hashes.
- Do not use words such as "native" or "qualification" as substitutes
  for describing the actual operation or test.

## 2. Required structure

Use the following structure for each numbered change record. Omit
irrelevant subsections; keep the required information.

| Section | What to write |
| --- | --- |
| Goal | What is wrong or missing? Why do we need this change? |
| Proposed change | What happens now? What will happen after the change? |
| Scope | What changes, what stays unchanged, and any dependencies. |
| Implementation | The necessary steps, in their intended order. |
| Verification | Concrete checks, expected results, limits and selected test scope. |
| Status | Planned, in progress or accepted, with actual evidence and open points. |
| References | Controlling issue, PR, revision or other useful links. |

For a small change, combine scope and implementation in the proposed
change section. Do not inflate a simple report to fill every heading.

The initial report is written before implementation. Update status as
evidence becomes available. Do not write planned tests as passed tests.
Keep the final delivery review separate, as required by development policy.

## 3. Verification

For each important requirement, explain what is checked, the expected
result and the method or limit. Use independent design values for CAD
geometry. For software, state the expected behavior and relevant failure
cases.

Before running CI, determine which files and modules are affected.
Read the actual CI selection rules, including automatic checks after
integration. Use the existing test project for infrastructure changes
where it proves the required behavior. Do not assume that a targeted
PR build also limits subsequent DEV or MAIN builds.

If the current selection triggers unrelated catalog tests, record the
reason and proposed test scope before implementation. Do not silently
remove a required check or bypass the merge policy.

## 4. Example — Enable TEST publication

# Change NNNN — Enable TEST publication

## Goal

Let an engineer inspect a model under development on the TEST website
before merging its pull request.

## Proposed change

The existing CI run already produces the CAD files. TEST publication
is disabled. Enable the existing publisher so that it can reuse those
files without rebuilding the model.

Only the repository owner can request publication from MAIN. The
workflow checks that the pull request, commit and successful CI run
match. After publication succeeds, it updates the website.

MAIN, DEV and EXP model output remain unchanged.

## Implementation

1. Enable the existing TEST publication job.
2. Check the owner and selected CI artifact.
3. Start Pages after successful publication.

## Verification

| Check | Expected result |
| --- | --- |
| Valid request | The selected model appears on TEST. |
| Invalid request | Wrong owner, commit or artifact is rejected. |
| Existing models | All existing DEV models remain visible on TEST. |
| CAD build | No second CAD build is started by publication. |
| Failed publication | Pages is not started. |
| Other environments | MAIN, DEV and EXP model output is unchanged. |

Run the existing publication tests and complete a real TEST publication
with the selected model. Keep the existing permanent integration checks.
Inspect their selection before merging.

## Status

Planned. The website has not yet been published.

## References

Link the controlling issue, PR and test results here.

---

## 5. Mandatory review before committing

Read the report again as an engineer unfamiliar with the code.

- Can I explain the goal and proposed change after reading the first
  two sections?
- Can I distinguish the existing behavior from the new behavior?
- Are the implementation steps and test expectations concrete?
- Are the scope, dependencies and unchanged behavior explicit?
- Have I checked the actual test selection and avoided unnecessary work?
- Are decisions, limitations, failures and unknowns visible?
- Are status and evidence accurate? Are detailed references separate?
- Can I shorten or simplify a sentence without losing a requirement?

If any answer is no, revise the report before committing it. A green
build does not make an unreadable change report acceptable.

Follow the existing development policy and change index. This skill
adds a writing and review requirement; it does not replace change
control, independent verification or the merge rules.
