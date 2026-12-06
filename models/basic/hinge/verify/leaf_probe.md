# Hinge leaf diagnostic — S112

This branch temporarily selects the leaf probe, not the public Hinge assembly.
The owner stays process-disabled and this diagnostic must not merge as a
replacement for the native revolute assembly. No change to supplied references.

Source: reference/Hinge Assembly.json and Hinge Assembly.sc; dimensions and
source pose are documented in reference/SOURCE.md. The original two primitives
overlap. The original SCPF consumer joins them into one leaf; retain that
contract without adding any fabricated hinge-pin or clearance geometry.

Independent checks on 2026-12-06: CadQuery 2.8.0 built the exact 40×30×3 mm box
and radius-4, length-40 mm cylinder at (0,33,4) along +X, fused them, and
verified one valid solid, seven faces, bounds (0,0,0)..(40,37,8) and volume
5576.40676623066 mm³. Independent integration of the plate/cylinder overlap
cross-section gives 5576.406766230664 mm³:
40 × [90 + 16π − integral from 33−sqrt(15) to 30 of
(sqrt(16−(y−33)²)−1) dy]. The independent expectation uses this analytic
value. Native CBPF execution is a separate check and is not yet claimed.

Full hinge acceptance is still blocked by CBPF #412: two occurrences,
grounded Leaf A, moving Leaf B, native non-flipped revolute joint at 60°,
limits 0–180°, matching local axis/clocking, native motion and save/reopen.
Do not replace it with static transforms. Remove the temporary leaf entry
selection and integrate the leaf in the genuine assembly only after native
joint support is qualified.

## Native baseline and saved edit candidate

Run [47697119513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47697119513)
at f800877c passed with volume 5576.406766230666 mm³ and exact expected bounds.
Native 1.132 s, host 15.059 s. Command counts show one component, one box,
one cylinder and one union. The new focused verification independently derives
volumes for each original dimension edit and restoration. Qualification of
that new check is pending; the actual hinge joint is still not implemented.
