# Change 0127 — V1 detailed panel integration

Issue #39, follow-up to 0126 / #398. Exact DEV `aba7cfb203a07ae044baf0312593e725e1d3f80f`, CBPF S128 `18dfc7c33ce0191dc572619cb4c41fbc374efb17`, SolidCraft 0.57.0. Predecessor ordinary and independent permanent gates passed.

## Objective and limits

Add a real Detailed representation of the existing V1 cabinet alongside the original Basic variant. Both use the same cabinet class, group placement, root dimensions and stored review view. Reuse the purchased Hub75Panel Detailed component as-is; do not assign the fictitious Basic envelope material to detailed bodies. Keep the 160 mm grid, alternating orientation, front datum, all wood/retainer/bracket geometry and original Basic STEP reference. No new owner, CAD API, CI mechanism, panel geometry, wiring or fastening design. Move the reusable final assembly declaration out of the selected entrypoint so both real variant entrypoints can select it via ordinary imports. Use the existing enum selection, component placement and named view API (pinned model-authoring guide, components.at-occurrence, occurrence_placement, with-exploded-view and existing hub75-panel/screen consumers).

## Acceptance

1. Existing Basic full verification including 24 edits, 12 named checks, physical STEP and presentation checks remains intact. Detailed variant independently checks 58 bodies across 23 physical placements: 18 existing cabinet bodies and 40 detailed panel bodies, five occurrences sharing one definition; exact signed frames, closure, color where previously specified, volumes, bounds and complete interference. Panel values derive from the independently retained panel expected geometry, not current observed candidate output. No new production STEP claimed for Detailed.
2. All 12 cabinet inputs retain the same 24 individual edit/restore transactions and original five selected reopens. Use the supported explicit multi-body assembly expectation format; derive changed cabinet rows from the existing independent Basic design expectations, and translate all eight independent panel body envelopes with the already specified occurrence origins. Reuse repeated complete rows with YAML anchors rather than duplicate identical rows. No new verification framework or reduced Basic checks. Record duplication as a limitation; do not silently change generic compact-edit behavior.
3. Nominal data connector rear Y=38.27, power connector rear Y=35, housing/pins rear Y=42.5. Rear board begins Y=100; independent gaps 61.73, 65 and 57.5 mm. Check native geometry and all-body interference, not a cable or insertion-path simulation. Panel-local bores and socket geometry retain existing component qualification; cabinet mounting, mating connector sizes, bends and electrical chain assignment remain open.
4. Review exact candidate and full both-variant gate before governed integration; permanent full gate and actual generated views after integration. V2 follows only after V1 evidence. Preserve existing public Basic ID and original immutable references; Detailed is a separate real representation, not a diagnostic root. Initial nominal geometry checks are not proof of assembly access or manufactured fit.

## Status

Reserved. Implementation and qualification pending.
