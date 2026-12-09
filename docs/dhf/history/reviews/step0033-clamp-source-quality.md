# Step0033 — Free tube clamp source quality

Accepted on DEV on 2026-12-09; #302, #133 A03/A11, Change 0060, PR #308.

The female clamp now builds the ring, rounded slide back, stopped receiving
slot and entry chamfer as separate model-owned construction methods. The male
clamp separates the full dovetail and lower/upper flank corrections. The
existing dimensions, formulas, sketch and feature names, feature order, two
public parameters and both independent reference contracts are unchanged.
No new geometry helper or private API. The common four-arc ring remains
pending CBPF #791; the three numeric entry picks remain pending CBPF #752.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | 6eb72b7593bcf1777b399d14a24c5b916648be51 / [48337787988](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48337787988) | Seven cases, eight clamp edits passed |
| DEV primary | 85590db2fe0513e90e39fed978037a814a7e980e / 48338389841 | Passed; no model owners selected |
| DEV impacted qualification | 48338418189 | Passed; no model owners selected |
| Branch cleanup | 48338394273 | Passed |

Compared both sets of changed paths relative to their common base
10202fd6; all five changed blobs match the accepted squash. Pin:
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17, SolidCraft 0.57.0.

The full candidate explicitly selected both Free clamps and five declared
Display Frame cases. It retained the two nominal STEP comparisons and
the four saved parameter edits per clamp, including envelope, volume,
bore and lip checks. CAD build and verification: 66.78 s; total build
pipeline: 78.34 s; three workers; six SolidCraft process starts.
The permanent gates did not repeat CAD because both owners remain
process-disabled. Do not describe those gates as seven additional CAD runs.

The PR opened at 15:33:15 UTC. The CI checkout was at 15:33:33 and CAD
finished at 15:34:58; the merge request was issued at about 15:35:53.
These are observed elapsed events, not measured active labor. The work
was briefly interrupted by the maintainer's clarification of the separate
M8 initialization rule. The original source was reviewed before refactoring;
no failed clamp CAD candidate occurred. A separate M8 branch required
reconciliation after the accepted step0034 review changed build.yml.
Keep future integrations serial where branch-local selection/index changes
would otherwise conflict.

No activation, publication, reference or tolerance change. Physical elastic
preload and alternate clamp geometry remain outside this acceptance.
Continue actual M8 consumer qualification and the remaining #133 audit.

## Physical part names — follow-up on 2026-12-09

Change 0074 / PR #334 separates part identity from the installation state.
The female and male geometry classes and shared geometry module have physical
names. Free remains the only qualified state. Both clamps and all five
display-frame cases passed full run 48386452506, including eight saved edits.
DEV revision 8997848dc978d40c8cd4377e20cfdaf40c7e1b7e passed CI 48387081365,
qualification 48387101614 and cleanup 48387084827. The full PR run took
96.62 s for CAD build and verification and 108.89 s for the total build
pipeline. Only the expected definition names changed; all geometry and
independent reference bytes remain unchanged. No activation or new step.

## Local female slot construction — follow-up on 2026-12-09

Change 0078 / PR #339 replaces the translated polygon vertex list with a
local rounded Path2D and one symbolic sketch move. The relative flank run
is 0.75 mm and the mouth land including its extension is 0.7 mm. All eight
local theoretical vertices agree with the original within 5.56e-17 mm in
independent arithmetic; all corner radii remain 0.15 mm. The independent
full CAD qualification, not this arithmetic, is the acceptance gate.
Exact-head run 48390860969 passed both Free clamps (four saved edits each,
both original STEP comparisons) and all five declared frame cases. CAD
build and verification took 101.14 s; total build pipeline 113.90 s.
Merged DEV revision 5d20c88c3b7136f04d0c1d8e6057ad82f89643ce. No design,
reference, pin, process or publication change. Male profile and flank
construction remain a separate source-review target.
Permanent DEV CI 48391388909, qualification 48391418877 and cleanup
48391392253 passed; no additional parked-model CAD runs claimed.


## Source authoring follow-up — 2026-12-09

Change 0079 / #341 subsequently replaced the male dovetail's section with a local dimension-driven Path2D, a symbolic datum move and independent mirrored flank contour. Both original clamp STEP comparisons, all five affected frame cases and eight saved edits passed in 48392631113. Ring and numeric edge selection remain upstream gaps.
