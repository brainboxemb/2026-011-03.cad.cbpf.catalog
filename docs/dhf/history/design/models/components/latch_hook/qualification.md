# Latch Hook — native S110 qualification candidate

Keep parked pending native execution and independent STEP parity.
The original native contour fixes the R5 arcs and tangent endpoints.
The new model uses the same exact outline, one native sheet base,
one physical two-profile cut (not annotation-only perforate), and one
native start-position fold. The source bend angle is fixed; no new
editable geometry contract is claimed.

Independent predicted formed volume: 966.4232651134778 mm³, computed from the
outline polygon plus two circular segments, minus two mounting circles,
times thickness, with the bend mid-surface versus neutral-axis allowance
correction. Original STEP is the independent geometric oracle.

S110 rejects native sheet components in the multi-root/component scope;
this standalone proof does not qualify use of the keeper as an occurrence.
No approximated latch assembly.

## Native result

Exact source 660ea2205825d8892a775c946336e0a974219b7e, full CI
[47687782274](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47687782274), passed on S110 / SolidCraft 0.54.1. Closed one-body envelope 20 x 24 x 10.5 mm; measured volume 966.4232651230436 mm³ versus 966.4232651268519 mm³ in the retained original STEP. Both 16 faces and 40 edges. Maximum surface deviation 2.4764895117362215e-10 mm, zero area outside 0.05 mm, spacing 0.25 mm, 413898 samples in both directions. The original two physical holes, one native cut, one fold and material contracts passed. Native 1.91 s; host 15.42 s; two sessions.

This qualifies only the standalone hook. Component-local native sheet creation and linked occurrence placement remain tracked by CBPF #413; keep `process: false` until the component contract is decided and qualified.

## S112 component qualification candidate

Exact accepted upstream source 33de6e39 (archive snapshot/step0112 at 4bc0de06; identical source tree). Restore the reusable @component and keep material at the standalone entrypoint. Retain the proven fabrication geometry, independent STEP and existing design checks; require actual native component creation. Keep process:false until component evidence, catalog pin #87 and downstream acceptance are established. This branch's pin is temporary until #87 integrates.

## S112 native reusable component

Full [47694164464](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47694164464) at 689118d5983d8c81f1f7c40c6905f52cb222bedf passed on accepted S112 (33de6e39). One native component creation, one sheet base, one two-hole cut, one fold, and original STEP parity (max 2.4764895117362215e-10 mm). Same 16 faces/40 edges, 966.4232651230436 mm³. Native 1.92 s, host 16.00 s. #87 merged S112 pin b22b5f77 after full 45-case catalog qualification. Activate the complete independent Hook owner, subject to this exact branch qualification and permanent dev regression. No new geometry or reference changes; the full Latch owner remains parked separately.
