# Change 0121 — Wood LED Display V1 assembly review

Catalog #40, after MFT model view (0119) and live capture adapter (0120). Start from DEV `0c718439679bc46d6be8090bcd6ce376fb6b55f8`. Exact CBPF S128 / SolidCraft 0.57.0. Candidate work can proceed while 0120 permanent gates run; no integration before they pass.

## Objective and limits

Add a named native assembly review view to the existing V1 cabinet only. The stationary wood frame is the datum. The glazing retainer, window and panel group separate forward; the corner hardware group separates rearward. Author four exact direct child references on the final assembly using public `with_exploded_view`, with fixed world-space offsets in mm. The group moves are presentation only. No physical occurrence, component definition, geometry, material, parameter, independent STEP or tolerance change. No Detailed representation substitution, cable routing, new APIs or renderer logic. V2 is a separate consumer after V1 evidence.

## Acceptance

- Existing V1-01–V1-08 remain green: 23 closed bodies, shared component identities, 24 native edits, existing edited reopens and independent production STEP. Default saved/exported geometry remains assembled.
- Reuse the existing independent panel-recess changed state to verify the persisted view. Read actual native parent IDs from verified occurrence paths, compare four declared translations and all 23 displayed body bounds to the independent assembled state plus expected group displacements. Verify volumes, closure, physical occurrence transforms and BOM remain unchanged. Restore assembled in finally, verify original body bounds and complete interference. No new parameter transaction or generic test framework.
- Declare one model-local exploded.png and use existing extra_views gallery. Confirm native rendering and visual composition after qualified integration. No PR publication.
- Candidate must pass full V1 qualification; prior 0120 permanent gates must pass before governed integration. Permanent V1 evidence and published DEV artifact required before acceptance.

## Status

Accepted via #392. Exact candidate `1b3ec7ce695af6f83eed0b498b907bf2f12ac483`, full 48577445474: 24 edits, 12 named checks, 23 bodies and independent STEP; 45.98 s CAD / 57.25 s pipeline. DEV `648b06ef09f2b2dae3975ee71b1dbb59d4b1e7e0`; ordinary 48578671214, full 48578693304 (35.58 s / 51.50 s) and cleanup 48578675995 passed. Inspected V1 PNG e7272e272fa0705164d85a359c2bdbd79b5fe59b in build f49ceadb2f2466377223d5914a3ec08ef34715d7 with exact generated gallery. Ordinary PNG and STEP blobs unchanged. First composition superseded by 0123; no physical/electrical design change.
