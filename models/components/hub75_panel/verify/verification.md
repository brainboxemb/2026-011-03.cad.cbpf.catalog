# HUB75 Panel — design verification

## Design intent and independent basis

One reusable panel component with Basic/Detailed representation. Basic retains its historical upright cabinet frame; Detailed uses local XY/Z and eight directly owned bodies. Independent detailed oracle derives from retained v2 native JSON 0f6421023ee2089e9c4b44746376222f28b275fd and original source expressions, not CBPF candidate output. [Reference source](../reference/SOURCE.md).

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| HP-01 | Basic: one closed body, min (−79.85,−7.25,0), max (79.85,7.25,319.71), volume 740336.4615 mm³; no native user parameters; #242B32. | [Basic YAML](basic.expected.yml), 0.0001 mm / 0.01 mm³. |
| HP-02 | Detailed: one component, no child components, eight directly owned closed bodies; housing bounds (−79.85,−159.855,0)..(79.85,159.855,17.5), volume 321824.066089855 mm³. Retain the independent eight-body geometry, appearance, identity and contact contract. | [Detailed YAML](detailed.expected.yml), 0.0001 mm / 0.05 mm³. |
| HP-03 | Six rear finite bores on X=±72, Y=−152/0/+152, radius 1.5, Z interval [2,15] mm, accessible flat floor at Z=2. Edited radius, positions and depth follow input; native radius, axis, area, axial centroid and actual center-ray floor verified. | Nominal, all ten edited/restore states and four edited reopens. Area tolerance 0.01 mm² absolute/1e−7 relative. |
| HP-04 | Eleven named Detailed inputs, strict native recomputation, correct independent geometry for every edit; no unexpected interference. | Native table and assembly edit contract. |

## Coverage and limitations

Five independent edit/restore pairs: depth 15/14.5, rear side rail 13/12.5, mount X 71/72, mount Y 151/152 and diameter 3.2/3 mm. Depth changes bore Z upper to 15.5, diameter changes radius to 1.6. Source features 40–45 use ±mount_x, −mount_y/0/+mount_y and depth+0.5 minus front depth; other bodies retain their independent geometry. The two positional replay housing volumes are 322523.2158809519 and 321834.8236726178 mm³; independent run 48046407599/artifact 16161365998. Four edited reopens: mount X=71, depth=15, diameter=3.2 and final diameter=3. The other states are checked in memory. All requirements remain independent, no physical continuous range or mass claim. No grouped-bore optimization is accepted.

Exact current numeric expectations are in the variant YAML; inherited tolerances are verification limits, not manufacturing tolerances. See the [verification guide](../../../../docs/verification.md).

## Historical evidence

[verification.md](../../../../docs/dhf/history/design/models/components/hub75_panel/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/hub75_panel/verify/verification.md))

[detailed/verification.md](../../../../docs/dhf/history/design/models/components/hub75_panel/detailed/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/hub75_panel/verify/detailed/verification.md))

Historical source and evidence remain unchanged; old paths refer to their pinned original context.
