# Step0034 — MFT physical model names

Accepted on DEV on 2026-12-09; #303, Change 0061, PR #304.

The maintainer identified implementation-oriented class names that had
escaped previous source quality reviews. The reusable module and class
are now MountingRailM8; the corner assembly is MFTRailCornerAssembly.
Live imports, metadata, README and the two native assembly definition
name witnesses follow the new names. No modeling operation, physical
expectation, occurrence label, model ID, reference blob, tolerance, or
toolchain pin changed. Historical records and SCPF source are retained.
The manual now requires names based on physical role, not construction
strategy. External callers must update old imports; no legacy alias.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full | f9f265fc / [48332797472](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48332797472) | Five cases, 47 edits passed |
| DEV primary | 48333743424 | Passed |
| DEV qualification | 48333764997 | Passed |
| Cleanup | 48333747854 | Passed |

Exact qualified f9f265fc341e698e22440628affd7ebb5265a00a and merged
DEV 7a9f6344f949c03861e6ef1dc1c1e6cb0d2cab8e share tree ac4d30e47b91db97f7194d0450ab995b47dd10e0.
CBPF S128 / 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.

The standard rail passed 28 edits (including both 50 mm and 2000 mm
reopens). The independent 50 mm variant passed initial geometry and
50→100→50 with both edited reopens. At 50 mm the exact expected volume
is 3951.400313430594 mm³, one round hole, one longitudinal slot, no
transverse slot, four 50 mm bends. Native suppression identity verified.
The bracket, corner assembly and Simple MFT passed ten, three and four
edits respectively. Current explicit switch remains unchanged.
Automatic pattern suppression evaluation is separate #305.

CAD 83.74 s, pipeline 94.58 s. Three workers; short case 3.45 s.
No speedup claim. Broad connector scans exceeded the call limit;
targeted live files and owner dependencies inspected, no exhaustive
whole-catalog rename audit claimed. No failed qualification. No
publication or activation. Resume #302 after the #305 evaluation.
