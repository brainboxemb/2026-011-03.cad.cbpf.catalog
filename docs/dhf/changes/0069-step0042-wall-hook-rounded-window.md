# Change 0069 — Wall Hook rounded window

Step0042; #133 A04. Base DEV 562b0c9bb5ae7b56e29ef4762b31f0d064f31eeb; CBPF S128.

## Objective

Evaluate the actual Wall Hook triangular window using public Polygon2D corner radii before the through cut, instead of resolving three solid edge locations with num(). The cut profile is constant along Y, so the intended three rounded vertices are physically the same as the existing axial fillets. Keep the outer profile fillet, front/back chamfer, tool bore, countersinks, component and drawing unchanged. Add source diagrams showing the XZ outline, window and access axis.

## Qualification

1. Confirm S128 public Polygon2D (x, y, radius) syntax from examples/parameter_polygon_radius/model.py and actual Wall Hook geometry.
2. Keep the existing independent nominal STEP, volumes, bounds, cylinder expectations and all nine screw edits. Only the implementation command count may change from two solid fillets to one solid fillet and three sketch fillets.
3. Add a changed-radius and restored-radius check (1.8 and 2 mm). Independently compute upper two window arc centers, Y interval and sweep from the triangle geometry, excluding the lower arc potentially intersected by the access bore. Both edits must regenerate a closed body; restored nominal also matches the existing full geometry and bores.
4. Full Wall Hook qualification including drawing exports. If independent nominal geometry fails or the symbolic window radius fails, retain original accepted design; report the actual blocker rather than adjusting tolerances.
5. Exact-head green CI, merge policy and permanent gates. No changed product design, reference, tolerances, parameter inventory, runtime or activation.

The candidate is diagnostic until full independent geometry passes.
