# Issue #119 — first flat module import migration (MFT)

Exact S121 catalog base `b5f7458fbdf00c10ba8d78b62e755420e6c492cb`. Remote's shared bounded preprocessor does not support local dotted imports. Migrate the existing MFT family to the already accepted CBPF S110 flat import contract, not a second resolver or source flattener. No geometric design or native parameter change.

- Guide Rail: rename generic component/material modules to unique `GuideRail.py` / `GuideRailMaterials.py`. Use the same class and material. Both Festool and Makita entrypoints and the actual Simple MFT consumer import those unique names.
- The historic SCPF profile modules are pure immutable numeric data; place their byte-identical Git blobs as `GuideRailFestoolProfile.py` (`bdc9595202ad73b0c62f4d421bde38aafe915481`) and `GuideRailMakitaProfile.py` (`762dc7606e49dceeb77d68cece78f668ea981b1c`) under active CBPF. Historical SCPF sources remain unchanged, not runtime dependencies. No new or edited coordinate data.
- The two MFT corner component entrypoints use their existing unique CBPF modules directly. Actual Simple MFT and corner assembly consumers already use these names; preserve their geometry/placement. Update Guide Rail source presentation paths, retain all variant IDs and process flags.
- Focused full scope: both Guide Rail variants, both corner components, corner assembly including internal explicit-repeat case, actual Simple MFT assembly. The CBPF pin and all independent STEP/profiles/tolerances stay unchanged. No qualification result claimed yet.

This is separate from the descriptor structural PR #128 and does not change frozen #125. Remaining HUB75 legacy dotted module paths will require a separately audited migration; do not broaden this change or flatten model source. Verify real project execution with the existing Remote/Runtime interface after the focused full catalog gate.
