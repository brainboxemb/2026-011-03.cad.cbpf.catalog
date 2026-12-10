# Change 0052 — Mounting Rail M8 source quality

Step0025, #278; related #5 and #133.

## Objective

Make the single length-driven sheet rail understandable as an example
of fabrication-first CBPF. Name its section and perforation dimensions,
derive complete-profile thresholds, separate blank, openings and folds,
and use the public rectangular sketch primitive. Reuse rail-owned
fixed section dimensions in its bracket consumer. Explain the native
conditional cut instead of introducing a zero-count workaround.

## Scope and acceptance

- Preserve the one public length input, 250 mm default, 50 mm internal
  qualification, fixed 27 × 18 × 1.25 section, 15 mm opening, R1.25/K0.40,
  four 90-degree folds, opening station/radius/count and suppression
  identity. No physical design or material change.
- Keep all independent YAML, STEP reference bytes, verification tolerances,
  28 primary and two short-stock edits and selected edited reopens.
  Preserve the independent historical two-opening delta.
- Select actual rail, bracket, two-rail corner and Simple MFT owner in full
  (five model cases including internal short); all existing checks pass.
  Reuse rail section constants only in authoring, not independent tests.
- Consider a symbolic fold sketch if it simplifies the actual native
  history; prefer the accepted fixed-direction line when a length-dependent
  sketch adds risk or unnecessary dependencies. Record the disposition.
- No upstream pin, model activation, process flag or publication change.

## Checkpoints

Inspect source and independent contracts; refactor; full exact-head
qualification and review; policy merge, permanent checks and retrospective.

## Status

Reserved on DEV 1b64829ce7b7f29d4df161ba58d5032742d421a9, S128
18dfc7c33ce0191dc572619cb4c41fbc374efb17.

Source candidate: fixed section and perforation constants name the physical pattern and derive all end thresholds; build delegates to blank, two cuts and fold methods. Rectangular primitive replaces the four-point rectangular polygon; its symbolic Y center keeps the fixed end at zero. Retain the proven fixed-direction public fold datum rather than add four dependent native sketch features solely for endpoint length. Existing native checks independently require all four actual bend lengths to follow stock length. Bracket imports the existing rail section interface; independent model contracts remain unchanged. Full qualification pending.

Accepted on DEV through PR #279. Exact full head 8c77ac4722e5a0a39b2ca3e55090c8e44d194088 passed 48309631689; merged DEV 87a2a1f6987f036d55c589cf29df0a31ac7ba29f has identical tree. Permanent primary 48310047176, independent qualification 48310065653 and cleanup 48310052037 passed (parked models excluded from automatic CAD). See [final review](../history/reviews/step0025-m8-rail-quality.md).
