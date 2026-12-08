# S121 catalog upgrade and actual length-driven MFT consumer

## Scope and evidence
CBPF S120 (#628) introduces the native revolute relationship. S121 (#633,
change 0288) fixes fixed scalar expressions in automatic sheet switches.
The accepted source 378aacfef98f915b5409a44dd865249019ebe2f8 and tagged
snapshot/step0121 84e953381052c73319491a52aea43ddcc3c7234a have the same tree
62b5e650cf036275fc876e3efae62fe4a860e326. Permanent upstream qualification
47877954744 passed. Keep SolidCraft 0.57.0 / container v0.3.13 unchanged.

The actual Simple MFT diagnostic at 9eed1ab532555d11fb022c09c7632a88d0acad49
failed at source compilation on S119. Adopt exactly its already-reviewed
length-driven source and independent checks into the canonical owner, retaining
the existing assembly class name and adapting only the reference sidecar path.
The reusable rail source is unchanged (blob 947aa54d66cbe9994a6545e6f8bb2972b4710814).
No fixed parameter workaround, manual repeat count, tolerance or asset change.
The 519 mm left rail gains the source-intended complete round at 512.5 mm;
its independent volume decreases by 153.39807878857 mm³. Its retained
historical STEP intentionally remains missing 17 actual cuts. All other
geometry, four saved edits, two exposed inputs, placement, linked identity
and reference obligations remain unchanged.

## Acceptance checklist
- [x] Verify immutable S121 tag and accepted source tree.
- [x] Targeted actual consumer: all 11 closed bodies, two linked 1000 mm
  rails and one independent 519 mm rail; 40/40/21 complete openings,
  two exposed root parameters, four saved edits, zero unwanted interference,
  independent historical left-rail delta of 17 regions.
- [x] Review exact native evidence; report upstream #620 only on success.
- [x] Reconcile the accepted rear-board verification work (#114) before
  starting full qualification; never invalidate its in-flight run.
- [ ] Full existing catalog (63 active cases) and all module tests on the
  exact final S121 candidate; no additional independent full rerun before
  the required source and gate are ready.
- [ ] Merge by policy and verify permanent DEV qualification.
- [ ] Hinge remains a separate consumer change after the accepted pin;
  no static joint surrogate or premature activation.

## Targeted evidence

Run 47880199845 at a02da896e916698700a4bfbb642e60141600647b passed
213 build tests and the actual Simple MFT native full case. All 11 bodies,
40/40/21 openings, linked definitions, independent reference and four
native edit/restore states passed. Historical left rail missing material:
17 regions and 2210.9207250064574 mm³. Native 121.12 s, host 135.24 s.
Original immutable STEP and rail module unchanged. Upstream #620 notified.
Reconcile accepted #114 (DEV 1e6f1937) before exact full candidate.
