# Change 0118 — Corner Bracket principal seat axis

Follow-up to catalog step0014, issue #331 and approved Change 0040. DEV baseline `fd07d5d1d0341fcddc5ab5399551f2b74091ac26`; CBPF S128 `18dfc7c33ce0191dc572619cb4c41fbc374efb17`, SolidCraft 0.57.0.

## Objective and limits

Apply the maintainer's explicit principal-axis correction to the vertical screw seat: replace `Vector(-1, 0, 0)` with `Axis.X`, retaining the exact symbolic AxisLine origin. A full 360-degree revolution about the same infinite line removes the same material regardless of the direction of that line. Keep the existing section and direct cut/pattern order. Document why the axis line is offset. The pinned revolve API and its executable turned-cylinder example support Axis.X; `RevolveIR` requires coplanar symbolic axis placement and currently rejects positioned/rotated sketch frames. The desired reusable local Path2D with positioned principal-axis revolve remains blocked by CBPF #840. No interim coordinate transformation or new helper API.

## Acceptance and checkpoints

1. Review the actual bracket source, verification specification, pinned authoring guide, revolve record, example and IR validation. Confirm the full sweep and unchanged line, section, parameters and pattern direction.
2. Select Corner Bracket and its two Wood LED Display consumers in existing full qualification. No other owners, pins, expected values, tolerances, activation or reference assets change.
3. All CB-01–CB-06, all 41 bracket edits, three edited reopens, signed cone-axis witnesses, Fillet production STEP and existing command counts pass unchanged. Both consumer full checks, independent references and edited assembly save/reopen checks pass. If the engine reports a different signed cone axis, investigate; do not weaken the evidence to force acceptance.
4. Review the exact candidate and integrate only through the existing merge policy after successful qualification. Record permanent DEV evidence separately. No claimed performance improvement from a direction-only change.

## Status

Accepted via #389. Exact candidate `24becc61a97f327c817cb6f2a40b388ef1cc0965`, full 48570953028: five variants, 93 edits, 32 named checks, three independent STEP comparisons. CAD 95.06 s, pipeline 107.18 s. DEV `3bd882503bc16ebae430b8fdf0858568b794f196`; ordinary 48572175465, independent qualification 48572196185 and cleanup 48572181863 passed. Only axis direction changed; #331 and CBPF #840 remain open for local principal-axis origin without AxisLine. No controlled performance gain claimed.
