# Change 0113 — Repository and CI architecture

Issue #381. Maintainer requested a readable repository and CI architecture, flow diagrams, step-level rationale and correction of redundant model registration. Base DEV 6187830da642ed6c44842d65dfe490dba298cf17. Compare the original SCPF catalog and template.cad.model-project, and read current AGENTS, development policy, CI manual, workflow YAML, selection, inventory, qualification, promotion, publishing and tests.

## Scope and acceptance

- One maintained architecture page, in the existing website content tree so the same source is readable on GitHub and rendered by Hugo. Link from README, design-history index, CI manual and agent guidance; keep commands and operational detail in the existing manual. No duplicate architecture document or new logbook.
- Explain configuration ownership, discovery, branch rules, exact SHA, five modules, job responsibilities, end-to-end flow, independent qualification, selection decision flow, evidence reuse, publication and failure handling, with source/test links. Explain why 0112 selected all owners and distinguish measured cost from design rationale.
- Full work-branch selection uses existing `modules: all` and `models: all`; explicit lists are for genuine subsets or parked owners. This documentation/website change selects only CI and Pages software tests and no models. Permanent selection remains unchanged. No model source, toolchain, acceptance limit, workflow or runtime implementation changes.
- EXP was deliberately omitted in PR #3 when CBPF became the standalone catalog; current parser defaults to exp and current experimental tooling supports it. Document the effective default; don't change root ci.yml merely for cosmetic parity (that would select full catalog under current policy). No EXP activation.
- Verify source/test links and actual read-only Pages rendering; inspect exact candidate CI and ensure no CAD models selected. Integrate only via /merge. Website publication still depends on normal stable renderer activation #178/#378; do not claim live publication from a preview.

## Status

Implemented candidate: single website-backed architecture page, GitHub/agent/manual navigation, flowcharts, step responsibilities and rationale, exact source/test references and full selection examples. Removed redundant inventory from the work request; CI and Pages software tests only. Root project configuration and all executable policy unchanged. Accepted candidate: exact 110518ef678d9d75e39a7caf82b220da3ea6df6a, CI 48543277770 passed 141 CI tests and 59 Pages tests (one existing skip), no CAD selected; read-only Pages 48543277645 passed. Merged a3a6c9861e654c6ae1b08b1bb604eb800ebb119d, permanent runs 48543480563 and 48543507106 and cleanup 48543484331 passed. Actual website publication still pending stable activation. Maintainer subsequently requested restoring the explicit EXP branch and isolated route, tracked in #383 / Change 0114.
