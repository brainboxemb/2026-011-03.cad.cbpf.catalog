# Native Hinge consumer on CBPF S121

## Intent
Actual catalog adoption of upstream S120 #412/#628 (included in S121).
The accepted upstream native test already proves generic joint behavior;
the catalog independently checks the supplied design geometry, actual
occurrences, exact historical 60 degree transform and intended motion.
Do not add another engine test suite or approximate the joint with a pose.

## Design
- Restore canonical cbpf/model.py using the accepted public Hinge source.
  Original source JSON/SC and independent leaf evidence are preserved.
- Correct the previously inferred frame direction: the bottom-rim normal
  is -X, not the +X extrusion direction.
- Existing verification supports parameter edits but not native joint
  edits. Add a reusable explicit joint_motion expectation, separate from
  parameter checks. Baseline verifies the actual native initial joint,
  independent grounded/moving components, snap frames and geometry.
  Full verification opens the saved model, drives the declared angles,
  checks limits, rigid geometry and poses, saves/reopens a nondefault
  state, and restores the original pose in an isolated session.
  No implicit test, hardcoded model name, duplicated generic source test
  or reduction of other owners' verification.
- Keep process:false on the first diagnostic; no publication until accepted
  S121 integration and full native consumer qualification.

## Acceptance
- [x] Unit tests with malformed/wrong joint, pose, body and limit evidence.
- [x] Focused full Hinge native run: exactly two closed independent bodies,
  source transform, native joint, 0/90/180 angles, clamping, stable identity,
  90-degree save/reopen and restoration to 60 degrees.
- [x] Activate the owner only after actual evidence and S121 DEV acceptance.
- [ ] Review exact source and current catalog impact; merge only by policy.

## First diagnostic and verifier correction

Run 47881061239 at 298d6ee1 passed 220 build tests and native creation,
including independent initial body bounds/volumes. The new verifier
incorrectly required the mocked `frame` snap shape. SolidCraft 0.57.0
source `crates/engine/src/cmd/joints.rs:1427-1438` and
`crates/doc/src/joints.rs:99-158` show that the actual `point` request
is persisted as `Snap::Point {point,z,x}`, not `Snap::Frame`.
Require the exact native point schema and all same local origin/axis values;
correct the stub fixture and reject the wrong snap kind. This is a catalog
verifier defect, not a CBPF or SolidCraft defect. No geometry change.

## Successful diagnostic and activation

Run 47881575015 passed on 37cb1c70, including 220 build tests and six drives, clamping, stable identities, 90 degree save/reopen and restored source pose. Native 0.926 s, joint motion 0.172 s. #115 merged on DEV at 46a5e6e2 after the exact 63-case gate. Activate Hinge, correct the model description, and requalify before policy merge.
