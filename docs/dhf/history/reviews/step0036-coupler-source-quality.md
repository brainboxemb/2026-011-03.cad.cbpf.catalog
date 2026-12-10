# Step0036 — HUB75 coupler source quality

Accepted on DEV on 2026-12-09; #310, #133, Change 0063, PR #311.

Source-first improvements:
- Four complete physical coupler class names now include Coupler; twelve
  rail/receiver entries and the actual MechanicalFrame use the new names.
- Shared rail/receiver geometry lives in cbpf/tube_interfaces.py, not
  under Edge. Edge keeps rear reinforcement and two stations; Corner owns
  its single station and tube clearance. Explicit rail/receiver paths
  replace the boolean dispatch and unused rail fit argument.
- Source docstrings and ASCII diagrams explain mounting axes, male slide,
  female groove, station locations, corner stock and frame layout.
  MechanicalFrame.build() separates seven couplers from optional tubes
  and eight clamps. AGENTS.md now requires readable source documentation.
- Existing dimensions, operation sequence and references preserved. Four
  assembly expectation files change only exact native definition strings.
  No compatibility alias or public variant ID change.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | f3ee0356 / [48341120482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48341120482) | 15 cases, 21 edits passed |
| DEV primary | 48341844824 | Passed; no model owners selected |
| DEV impacted | 48341875733 | Passed; no model owners selected |
| Cleanup | 48341850049 | Passed |

Exact qualified f3ee035684db6c07bb1dadc61f1ebbdcffbabe76 and DEV
c4c234e255c6990af0a8e8aa083921c50769ad5a share tree
83bf599fc5b87e2a6bc75fdf18dccf3b0221b31a.
CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.

Full existing qualification selected ten coupler variants and five
two-panel frame cases, including patterned assembly entries. CAD build and
verification 134.00 s; total pipeline 145.35 s; three workers; six
SolidCraft process starts. Permanent gates select no CAD owners under
process:false. A static scan of 61 other active model Python files found
no old names or obsolete interface imports. No new test infrastructure,
reference, tolerance, activation or publication change.

Change was reserved after #310 opened at 15:44:15 UTC. The PR opened
15:49:07; exact checkout 15:49:18; CAD finished 15:51:46; squash
15:52:34. No failed CAD run; one connector call-count limit during
inventory and one JavaScript syntax error before the source write were
corrected. Timestamps are elapsed events, not measured active labor.

Remaining source work: shared mounting dimensions and rear reference
features still depend on Center/Edge modules; review ownership separately.
Existing tangent profiles and numeric rail-entry picks are not yet
replaced (CBPF #752). No claim that all coupler source quality is complete.
