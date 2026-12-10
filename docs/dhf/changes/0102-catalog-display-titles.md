# Change 0102 — Human-readable catalog titles

Issue #351. Complete the presentation-name review after the source path normalization. Current model metadata contains Python-style names such as CsgCube, SamplePlate, CornerBracket, FlexBenchDog, GuideRail and BasicHub75Screen2Panel. These are website labels, not Python identifiers.

## Scope and design impact

Use ordinary engineering titles with spaces and consistent capitalization: CSG Cube, Sample Plate, Corner Bracket, Flex Bench Dog, Guide Rail, Basic HUB75 Screen (5-Panel / 2-Panel), and Simple MFT Assembly. Preserve acronyms, dimensions, product names and variant distinctions. Edit only presentation labels and their human-readable prose/alternative text in the affected model.yml files; retain deliberate references to Python classes where relevant. Do not rename physical CAD definitions, occurrences, parameters, public IDs, aliases, source paths or reference files. No CAD construction or verification change. No publication or model activation.

## Checkpoints

1. Review the existing owner metadata and Pages metadata adapter; use the complete public variant inventory rather than the temporarily active subset.
2. Update the eight affected model.yml files. Verify that only intended human-facing strings change; all ci.yml, CBPF sources, expected values and reference blobs remain identical.
3. Extend the existing Pages metadata test to check all configured public variants, including parked owners, and require human-readable titles. Qualification-only cases remain excluded. No new framework. Run the existing Pages and CI module tests on the exact candidate; inspect any metadata failures rather than disabling the checks.
4. Integrate with the normal /merge path after a successful candidate. Confirm independent permanent qualification and branch cleanup. Actual generated-site rendering and Windows CAD execution are outside this metadata-only change and the publication freeze remains in effect.

## Status

Eight presentation files updated; no CAD identity or source edits. Existing Pages metadata test now includes parked public variants and checks titles for concatenated Python-style words; exact-head tests pending.
