# Change 0015 — i002 engineering quality and verification documentation

Approved by maintainer 2026-12-08; #168. Dependent integration boundary: #165/i001 permanent MAIN and Pages, plus i001 review. Draft preparation may proceed without moving DEV during promotion. Remote #119 stays deferred until a stable release is available.

## Objective and scope

Make the current design and verification contract understandable without reconstructing historic CI notes. Apply the shared meta.cad.solidcraft Python style and engineering principles, including Stepdown, descriptive docstrings, type hints for maintained verification functions and helpful assertion diagnostics. Start with BoltedFlange; review the standard before extending it across owners. Keep model geometry, expectations, tolerances, edit sequence and execution policy unchanged. No new framework, CI schema or generic resolver. Do not remove tests solely because their purpose is not yet documented.

## Information ownership

- verify/verification.md: current design requirements and verification methods, independent derivation, applicable state, tolerance and evidence; not a diary. Existing requirements.md must be reconciled into one current contract, not maintained in parallel.
- *.expected.yml: executable nominal expectations; *.verify.py: behavioral verification. Explain nontrivial math and risks, not every line.
- docs/dhf/history/design/: retained historical model notes, with original source and links; existing qualification.md evidence must not be discarded. Numbered changes and accepted reviews document new work. Keep model-local links to relevant history.
- Product source stays in cbpf/; generic runner documentation stays in docs/verification.md.

## Ordered checkpoints and acceptance

1. Inventory current docs and Python verification ownership (27 *.verify.py, 22 verification.md, 11 qualification.md and 3 requirements.md at 5bf70a41; shared helpers additional).
2. BoltedFlange pilot: preserve historical note byte-for-byte; replace active verification.md with traceable current requirements; explain nominal volume, all eight cumulative and seven independent edits, fixture behavior, limits of reopen evidence and existing tolerances. Do not claim a manufacturing tolerance or full edited persistence check without evidence.
3. Reorder primary tests before helper, document all eight tests and the helper, use existing probe types, meaningful diagnostic messages and unchanged acceptance conditions. Verify no change in test inventory, edit values/order, analytic formula or native calls; nominal YAML values and model source unchanged.
4. Qualify pilot through existing full owner gate and relevant cheap checks. Review whether the result is concise and usable. Resolve documentation ambiguities before rolling out.
5. Inventory the remaining owners and group coherent follow-up changes, reconciling duplicate historical notes and requirements. Do not mass-rewrite before the pilot proves the convention; independently qualify executable changes at the appropriate scope.
6. Only after i001 is complete and current DEV is reconciled, integrate via /merge; verify permanent impacted gates. Final i002 report at docs/dhf/history/reviews/i002-engineering-quality.md after all accepted scope, including gaps and actual evidence.

## Status

Accepted on DEV at 238bf59f (PR #169). Pilot and complete catalog qualification, permanent DEV build and independent full qualification passed. See the [i002 review](../history/reviews/i002-engineering-quality.md) for exact evidence and process deviations.
