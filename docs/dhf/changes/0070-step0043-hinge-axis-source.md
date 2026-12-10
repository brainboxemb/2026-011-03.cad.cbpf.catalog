# Change 0070 — Hinge axis source

Step0043; #133 A14. Base DEV a17f64f38b8014eed0d9ed179b724dcb1e625df8; CBPF S128.

## Objective

The reusable leaf defines knuckle_y_mm and knuckle_z_mm, but its explicit AnchorFrame duplicates the default 33/4 mm coordinates. Use the same leaf fields to define its fixed construction-time axis and the knuckle placement. Describe the component-local axes and non-flipped mating intent directly in the model. Use the public wildcard import.

This is the existing fixed-dimension joint example. AnchorFrame in S128 requires finite literal coordinates; do not claim native editable anchor association or introduce num() to hide that restriction. Keep the existing field names, native definitions, source pose, joint name, limits, and parameter inventory.

## Qualification

Select only Hinge, full existing independent bounds/volume and joint-frame/transform checks, six drive requests, save/reopen at 90 degrees, and restored 60-degree pose. Retain all expected files and numerical limits. No change to source reference, pin, process flags, or publication. Merge only with exact-head full acceptance and normal permanent gates. No new diagnostic model or claim of arbitrary field override qualification.
