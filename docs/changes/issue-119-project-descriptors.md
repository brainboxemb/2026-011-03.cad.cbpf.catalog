# Issue #119 — version-controlled catalog project descriptors

Frozen source: `b5f7458fbdf00c10ba8d78b62e755420e6c492cb`, CBPF S121. Inventory: 37 model-side ci.yml files, four of which are groups; 33 actual CBPF owners, 49 public variants, 15 internal-only cases. All eligible owners receive one descriptor. The first public variant in owner ci.yml is the initial default; no model, variant, process flag, qualification or reference has changed.

## Descriptor inventory

| Owner | Default entry under cbpf/ | Import scope |
| --- | --- | --- |
| models/assemblies/simple_mft_assembly | `model.py` | existing ordered root CI scope |
| models/assemblies/wood_leddisplay_V1 | `model.py` | existing ordered root CI scope |
| models/assemblies/wood_leddisplay_V2 | `model.py` | existing ordered root CI scope |
| models/basic/bolted_flange | `model.py` | none (self-contained) |
| models/basic/bracket | `model.py` | none (self-contained) |
| models/basic/csg_cube | `model.py` | none (self-contained) |
| models/basic/hinge | `model.py` | none (self-contained) |
| models/basic/plastic_enclosure | `model.py` | none (self-contained) |
| models/basic/plastic_enclosure_pi | `model.py` | none (self-contained) |
| models/basic/plate | `model.py` | none (self-contained) |
| models/basic/sample_plate | `model.py` | none (self-contained) |
| models/basic/sheet_metal_bracket | `model.py` | none (self-contained) |
| models/basic/vent_plate | `model.py` | none (self-contained) |
| models/basic/wall_hook | `model.py` | none (self-contained) |
| models/components/corner_bracket | `model.py` | existing ordered root CI scope |
| models/components/flex_bench_dog | `model.py` | existing ordered root CI scope |
| models/components/guide_rail | `festool.py` | existing ordered root CI scope |
| models/components/hub75_frame_coupler | `center/variants/plain.py` | existing ordered root CI scope |
| models/components/hub75_frame_tube | `model.py` | existing ordered root CI scope |
| models/components/hub75_panel | `detailed.py` | existing ordered root CI scope |
| models/components/hub75_tube_clamp | `female.py` | existing ordered root CI scope |
| models/components/latch | `model.py` | existing ordered root CI scope |
| models/components/latch_hook | `model.py` | existing ordered root CI scope |
| models/components/mft_rail_corner_bracket | `model.py` | existing ordered root CI scope |
| models/components/mft_rail_corner_insert | `model.py` | existing ordered root CI scope |
| models/components/mounting_rail_m8 | `model.py` | existing ordered root CI scope |
| models/components/simple_mft | `model.py` | existing ordered root CI scope |
| models/simple-box | `model.py` | none (self-contained) |
| models/subassemblies/benchdog_clamp | `model.py` | none (self-contained) |
| models/subassemblies/hub75_display_frame_2panel | `standard.py` | existing ordered root CI scope |
| models/subassemblies/hub75_screen | `model.py` | existing ordered root CI scope |
| models/subassemblies/hub75_screen_2panel | `model.py` | existing ordered root CI scope |
| models/subassemblies/mft_rail_corner_assembly | `model.py` | existing ordered root CI scope |

No new resolver: the structural discovery gate validates actual owner configuration, public entrypoint, explicit schema fields and CI-relative path equivalence. AST classification distinguishes self-contained public scripts from those importing project modules; it does not resolve or execute sources. Local scope is the existing configured catalog namespace for every imported project, rather than a second manually maintained dependency graph. This intentionally needs the catalog root as the authorized Explorer workspace for projects with imports. Standalone projects need no broader root. No native build is selected in this draft; CI module tests are the first gate.

## Known runtime limitations (verified from source)

- Current Remote dev `src/project.rs`, `ProjectInputs::capture`, refuses Run/Validate if active script != descriptor entry. [Remote #285](https://github.com/brainboxemb/tool.cad.forge.remote/issues/285) tracks selecting alternate real model scripts without rewriting the descriptor or creating extra schemas. The default opens normally, but alternate execution is not accepted.
- Shared Runtime main `crates/forge-runtime-host/src/project_preprocessor.rs` rejects dotted local imports. Actual S121 default source inspection found those imports in Simple MFT assembly, Guide Rail, HUB75 Frame Coupler, HUB75 Frame Tube, HUB75 Tube Clamp, MFT Rail Corner Bracket/Insert and HUB75 Display Frame. These are legacy CPython package paths, not the accepted S110 flat module convention. Transitive and alternate variant audit remains required. Do not mask the gap with a source concatenator, native fallback or permission expansion.
- Wood LED V1/V2 depend on unique `CornerBracket` and `HubPanel` flat modules; Latch imports its real `Latch` module, and simple single-file models need no project modules. These are useful representative actual projects for the Runtime/Remote source parity test after the structural gate.

## Remaining acceptance

1. Qualify structural CI on this exact branch; review actual import graph and migrate legacy dotted paths to recognizable unique flat module filenames without design changes, with affected-consumer qualification.
2. Use actual Remote/Runtime project open, validation and Run with representative standalone, multi-file, variant and cross-owner sources; compare effective source identity against catalog CI. Record versions and evidence. No claim of full execution based on descriptor coverage.
3. Review catalog authoring guidance and linked template follow-up; integrate only after frozen S121 promotion and all applicable gates.
