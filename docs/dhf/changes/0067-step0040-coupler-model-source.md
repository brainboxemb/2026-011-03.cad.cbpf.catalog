# Change 0067 — Corner native-radius diagnostic

Separate experiment for step0040, #318 / #12. Base DEV ab3d2577; S128.
Use public Path2D radius elements on the actual Corner coupler, with
exactly the existing theoretical vertices and radius expressions. No
changed dimensions, radius clamps, reference or acceptance limits.

Full existing coupler and Display Frame qualification. The existing
Small/Large tangent spans are negative (#12), so this experiment may fail
saved edits. Compare real evidence rather than assuming an API defect.
Do not merge this diagnostic; record the result on #318/#12. A corrected
radius domain and changed geometry require a separately approved design.

First exact diagnostic 6d7f075 / 48347987724 failed both handed Corner
variants at Medium -> Small: native Rounded Corner stock sketch would
flip. This confirms the known invalid tangent domain, not an import defect.

Second diagnostic: test the historical #12 candidate, reserving 0.25 mm
of straight tangent length after the neighboring outer radius. Expected
inner radii 8.8734375 / 10 / 8.395 mm (Small/Medium/Large). No changed
reference/expectations; record whether the changed geometry matches the
legacy contract. Not an acceptance candidate.
