# Change 0062 — Actual folded M8 rail automatic suppression

#305; reserved on DEV 7a9f6344f949c03861e6ef1dc1c1e6cb0d2cab8e; S128. Experimental candidate only.

The maintainer requests a tested 50 mm actual rail and the new automatic
pattern option. Existing explicit-switch model passes direct 50 mm and
native 50→100→50 (run 48332797472). S127 requires positive initial count:
a later zero suppresses the exclusive cut. This is an intentional
contract, not missing support for subsequent 50 mm native edits.

Evaluate count=max(0,...) and auto_suppress=True with no explicit
feature switch, on the actual folded component. Author the short-stock
entry at its valid 250 mm default, explicitly set 50 before save, then
reuse all 30 existing native edit tests, exact openings, folds, volume
and reopens. Do not silently enlarge inside the reusable component.
Do not merge if direct initial 50 mm construction must remain supported.
Consumer assembly gates required before adoption; no pin, reference,
tolerance, model-ID or physical geometry change.
