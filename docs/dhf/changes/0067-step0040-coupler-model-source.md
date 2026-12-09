# Change 0067 — Coupler model imports and Corner contour

Step0040; #318, #133; related #11 and #12. Base DEV ab3d2577, CBPF S128.

Use the existing execution.import_paths (models/**/cbpf), unique reusable
module names, module-qualified dimensions and the public CBPF wildcard
import in authoring sources. Preserve independent geometry, public variant
IDs, parameters, materials and tolerances. Rename vague contour functions
by their physical role, document the actual contour and separate build
stages. Compare against Center's existing named construction.

First qualify the import and naming changes on the ten coupler and five
frame cases. Separately evaluate public Path2D radius syntax with the
existing radii. #12 documents negative tangent lengths in Small/Large:
a radius correction would change the design and needs independent approval.
Do not merge a failing radius experiment or replace independent references.
No new generic CAD API, runtime path configuration, activation or publication.

Implemented import and naming candidate using existing configured roots. Corner rounded profile uses descriptive dimensions; existing exact arcs retained for separate radius diagnostic. Full qualification pending.
