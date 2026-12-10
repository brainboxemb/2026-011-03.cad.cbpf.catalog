# Change 0097 — Model owner directory naming

Issue #351. Complete lowercase snake_case spelling in the maintained model-owner directory hierarchy.

## Scope and design impact

| Existing root | New root | Public owner ID |
| --- | --- | --- |
| models/assemblies/wood_leddisplay_V1 | models/assemblies/wood_leddisplay_v1 | wood-leddisplay-v1 |
| models/assemblies/wood_leddisplay_V2 | models/assemblies/wood_leddisplay_v2 | wood-leddisplay-v2 |
| models/simple-box | models/simple_box | simple-box |

Use lowercase snake_case for source owner/group directories; retain established acronym/version spelling in physical labels and class names and keep existing public IDs, URL routes, group membership and hierarchy. Do not change any CAD source, model configuration, verification or reference bytes. Move each entire owner tree atomically (51 files total), including its locally retained historical sources without editing them. Do not rename archived documentation or public routes. Update the existing selection fixture to reference current source paths; preserve historical deletion examples. Document the convention in AGENTS.md, the authoring skill and manual.

## Checkpoints and acceptance

1. Inventory all 33 model owners and 98 maintained CBPF Python files at DEV ff1278d70b4a169d5d624ff0a964bf5c4681bec9; identify directory spelling and external path references. Audit actual model config/metadata, source references and local documentation, and retain archival links unchanged. No case-folded duplicate destination.
2. Reserve the change, then atomically move exact Git trees. Compare every moved file's mode and blob SHA; the new owner directories must contain exactly the old contents. Confirm owner IDs, process flags, group hierarchy, public routes and exact independent requirements remain unchanged.
3. Exercise existing CI selection and discovery tests using the current source path and discovered model roots, including the complete direct panel consumer set. Add an inventory assertion for maintained owner directory and Python filenames in the existing CI suite, not a new framework. Select both cabinets and Simple Box for full CAD verification. Retain the cabinets' 52 edits, 12 edited reopens and two independent STEP comparisons; Simple Box nominal geometry unchanged. No new CAD checks or activation.
4. Review exact head CI; integrate via /merge; verify permanent CI, qualification and cleanup. No publication or promotion. Windows execution remains unverified unless actually run.

## Status

Three entire owner trees moved with original tree SHAs. Existing catalog configuration/metadata (71 files), 32 Python files under moved roots and 103 current model Markdown files inspected for old path references; four intentional links into DHF history retained. Previously audited module tests and live docs reviewed for affected source paths. No public ID or geometry edit. Naming and selection checks updated. PR #362 full three-case qualification passed in run 48513033803 (132 CI tests, 52 cabinet edits, 12 edited reopens, two independent STEP comparisons; CAD 46.66 s, pipeline 61.66 s). Integrated DEV 7093e347afafba78993c8a9b9fed82bc4481be9f; permanent CI 48513347975, qualification 48513364258 (active Bolted Flange only) and cleanup 48513351186 passed; remote code search reported incomplete results, so no claim of exhaustive external-link discovery.
