# HUB75 single-component representation (CAD #462)

Maintainer-approved: one component class, ordinary Python RenderDetail enum
(as in CornerBracket.CornerType), thin Basic/Detailed creation wrappers, no
artificial material model. Uses existing accepted Forge S99 without any
upstream API changes. Both representations share a local XY/Z datum. Basic
wrapper retains the historical upright fixed cabinet-facing artifact datum.
No changes to canonical IDs or existing snapshot cameras.

The expected geometry and six edit/restore states are copied from the accepted
independent #460 source-derived oracle. All numerical tolerances, geometry,
parameter edits, colors and interference checks remain. Ownership is now one
physical component with eight directly owned bodies for Detailed, one for Basic,
without child components. Artificial density/mass checks are removed on explicit
maintainer direction. Retain the independent source replay under detailed/forge/.

Exact accepted S99 focused CI 47556795246 at 385ddb925 passed both variants,
120 build tests and 28 Pages tests. Basic retains zero native user parameters;
Detailed retains eleven and all six saved edits/reopens. The native component
tree has exactly one physical panel component and no children in either
representation. No unchecked bodies or unexpected interferences.
All six edits report nonzero recomputation/restoration counters, including the
two former #494 exceptions. Remove those two allowances from this model's
contract; require the ordinary strict counter gate for every edit again.
This does not prove upstream #494 is resolved in other models.
Native wall 26.88 s; host pipeline 45.64 s.

Final full active catalog qualification required before governed squash into exp.
PR #461 must be reconciled with the new panel ownership, not the old hierarchy.

## Representative persistence (#10)

Retain all six independently verified native edit/restore states and strict
counter, component, color and interference checks. Reopen only depth 15 mm
(linked body geometry and placement), hole diameter 3.2 mm (feature edit),
and hole diameter 3 mm (final restored design). Other states are verified in
memory. The saved baseline is still independently reopened. This separates
serialization coverage from design coverage; no expected geometry is changed.

Accepted native evidence: focused PR #57 run 47654410735 and independent
permanent regression 47655477141 at 26a72d8e. Detailed panel retained all
6 edit/restore states and 3 explicitly selected edited reopens;
all required independent geometry checks passed. The source and reference
geometry are unchanged. Since #58 these model-local verification notes and
contracts do not propagate native regression to consumers; changes to the
shared model source still do.

## Six finite rear mounting bores — independent acceptance (#10 / #124)

Source: retained [v2 native source](../reference/SOURCE.md) and original
[detailed SCPF design](../detailed/scpf/model.py), not candidate output.
In the local/world frame of the standalone Detailed panel, exactly the
six specified axes at X=−72/+72 and Y=−152/0/+152 must have cylindrical
wall radius 1.5 mm, interval Z=2..15 mm, and an accessible flat floor
at Z=2 mm (nominal 13 mm depth). For the existing depth edit to 15 mm,
the interval is Z=2..15.5 mm (13.5 mm depth). For the existing diameter
edit to 3.2 mm, radius becomes 1.6 mm with nominal axial interval.
Rail edits and restores retain the nominal bore contract.

Use the existing geometric acceptance tolerance of 0.0001 mm and
the existing cylindrical-wall area tolerance (0.01 mm² absolute,
1e-7 relative). Native wall radius, axis, area, axial centroid and a
center ray from the rear verify these requirements on the independently
matched housing body. The nominal, six edit/restore states and three
selected edited reopens carry the requirement; no extra parameter
transaction is introduced. Existing volume, bounds, all eight bodies,
appearance, identity and interference checks remain. No continuous
parameter range or new product geometry is claimed.

First qualify the existing ungrouped design; only then compare the
six-profile sketch candidate from #124 against the same expectations
and all actual affected consumer models. No candidate-derived oracle.

## Additional positional qualification from retained source

The original v2 features 40–45 explicitly use the independent expressions
`±mount_x`, `−mount_y/0/+mount_y`, `depth + 0.5 mm`, and
`(depth + 0.5 mm) − front_depth`. Existing depth/rail/diameter changes did
not exercise relocation along either axis. As additional discrete design
states, evaluate each coordinate independently, then restore nominal before
the next change. These do not assert a continuous allowed range.

[Diagnostic #162, run 48046407599](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48046407599)
reused the unchanged owner-local reference-replay.py, on the immutable
retained v2 JSON (Git blob 0f6421023ee2089e9c4b44746376222f28b275fd) and
S121 / SolidCraft 0.57.0. The independent housing results are:

| State | Housing volume mm³ | Generated STEP Git blob |
|---|---:|---|
| Nominal | 321824.066089855 | 9ed15b4883e6452016d7a73b25e664373a86faa0 |
| mount_x = 71 | 322523.2158809519 | 23c89c91d7df7ea7370eb62cf2bb4991fc86d602 |
| mount_y = 151 | 321834.8236726178 | 7ec3c8d23adc37da8a096e17fc25c1bf14a481cd |

All housing bounds remain [-79.85,-159.855,0]..[79.85,159.855,17.5].
Artifact 16161365998 retains actual generated independent STEP and numeric
replay evidence. Features 48–57 (connectors and marks) have no mount_x/y
expression dependency, so their independently accepted geometry is unchanged.
Both new states check all eight bodies and all six relocated finite bores;
restore to nominal and retain the prior final diameter restore checkpoint.
The changed X state is an additional representative persisted position.
The resulting contract has ten edits, four edited reopens, no new model
or geometry tolerance. Native candidate evidence must still pass.
