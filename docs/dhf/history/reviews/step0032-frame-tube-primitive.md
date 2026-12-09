# Step0032 — Frame tube primitive review

Accepted retention decision on DEV, 2026-12-09; #299, Change 0059, PR #300.

The public Tube(d=10, wall=1, h=length_mm, axis=Axis.X) passes the
independent annular geometry and three native length edits. Its native
cylinder and shell do more geometry work than the existing two-circle
sketch and single extrusion. Retain the current clear construction;
do not change source solely to shorten it. [CBPF #793](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/793)
tracks more efficient public Tube lowering or shell optimization.

| Gate | Exact revision / run | CAD seconds | Pipeline seconds | Three parameter edits seconds |
| --- | --- | ---: | ---: | ---: |
| Historical annular | 4db87f56 / 48278998894 | 1.19 | 15.11 | 0.04 |
| Tube candidate | 8687efab / 48329162206 | 2.56 | 14.80 | 0.71 |
| Final annular | f38636be / [48329617996](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48329617996) | 1.25 | 14.87 | 0.04 |

All three runs passed. Candidate host EPYC 7763; annular hosts EPYC
9V74. Not a controlled comparison, no causal slowdown multiplier
claimed. The observed edit-cost signal warrants retaining the simple
existing geometry, not increasing consumer qualification scope.
No geometry, public parameter, command expectation, tolerance, source
blob or reference changed. No assembly expansion necessary.

Exact final f38636bec937d39c71f7a7fcb14a8212b572e0c6 and merged
DEV baca75091c512bb97b365b3adec694ae7eca31bb share tree abe84e68a09426ecbff26c2976254790cb30a237.
Permanent primary 48329873816, qualification 48329893258 and cleanup
48329877813 passed. S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17,
SolidCraft 0.57.0.

Issue opened 14:51:15 UTC; candidate PR 14:52:13, candidate run
completed 14:52:50, final run complete 14:54:56, merged 14:55:40.
No failed test. Active labor not independently measured.
No publication or activation. Next: review clamp source structure
and semantic finishing, while curved-slot #791 remains parked.
