# Change 0112 — Exact merge dispatch and stable Pages restoration

Issues #378 and #178. Maintainer requested the remaining publication and active MAIN workflow correction on 2026-12-10. Base DEV f3ae18552119214230020b62634cf06d05142995 (Change 0111, full candidate 48536676605 passed 52 cases and all five modules). Permanent DEV activation evidence still to be checked.

## Objective and scope

Eliminate the stale ordinary CI dispatch seen after #376. Bind the successful merge API result SHA to the ordinary CI workflow input and wait for the base ref to advertise that revision before dispatch. Ordinary permanent build must reject a requested/event/checked-out/current remote SHA mismatch before selection or publication. Schedule independent qualification from the same requested SHA, not a stale event SHA. Keep the existing immutable qualification and publication checks. Do not repair by modifying history metadata or bypassing the merge policy.

Enable the already-reviewed i004 stable Pages assembler on MAIN and normal stable build publication only after the qualified inventory is restored. Remove only the temporary stable-promotion refusal; retain exact full proof or the existing exact independent receipt reuse and normal full fallback. The first promotion uses the existing MAIN dispatcher, so the new permanent-source guard is required. Enable the read-only Pages PR check against exact durable source plans. Keep DEV automatic Pages dispatch frozen until MAIN actually has the new assembler; restore it in a subsequent bounded change. Keep rolling TEST authorization frozen, no direct MAIN writes or changes to CAD source, verification limits, pins, scope exclusions, or historical generated outputs.

## Checkpoints

1. Use existing module tests to cover merge-ref propagation, explicit source input, missing/stale ref rejection, exact ordinary source check and qualification routing. Verify normal push/manual dispatch remains supported and rejected dispatch does not write.
2. Select all five modules and full catalog on candidate branch (33 owners, 52 cases); verify exact candidate and read-only Pages check. Inspect Change 0111 permanent build and independent qualification at its actual SHA.
3. Governed DEV merge after candidate passes; exact permanent full/impacted qualification and complete generated DEV plan, excluding three private cases. No automatic legacy Pages dispatch.
4. Only after valid DEV gates, use normal DEV-to-MAIN promotion PR with complete exact qualification and ordinary build checks. Check promotion and new MAIN publication/Pages actual sources, generated 49 public variants per lane and site provenance. Verify the active default-branch merge dispatcher before closing #378.
5. Restore DEV automatic Pages dispatch after MAIN is ready; document results and close #178 only after verified website publication. Do not claim completion based on green run metadata alone.

## Status

Implemented candidate: merge-result SHA is passed explicitly to CI after bounded ref propagation; ordinary CI checks event/checkout/remote revision, and independent schedule requires matching request/event. Existing tests extended. MAIN build publication and read-only durable Pages verification enabled; Pages publisher stays stable-only. DEV dispatch and rolling TEST remain frozen. Candidate and permanent qualification pending.

Initial candidate run 48538566573: CI and merge-policy modules passed 141 and 21 tests, respectively; the Pages module retained an additional assertion of the temporary freeze in test_site_contract.py:330, so CI stopped before CAD. Actual read-only Pages run 48538566908 passed the DEV durable scope, using exact source f3ae18552119214230020b62634cf06d05142995 and renderer 52099c7ae4eaf57d5ab5693c01188e9427e25742. Correct the obsolete freeze assertion while retaining explicit MAIN dispatch and read-only PR permissions. Requalify exact head.

Accepted: #380 merged 6187830da642ed6c44842d65dfe490dba298cf17. Exact candidate 2d54308291b47347bdab3e624665412dc95c51fd passed 48538804288 (52 full cases, 338.96 s pipeline); permanent build and independent qualification passed. Active MAIN corrected by promotion #385, merge 7f2d8b38974e02d6f182c2e23d7dfa99ac52d80f. Exact promotion reused independent evidence; ordinary stable build 48550740400 passed and stable Pages 48551318826 published ffa10e8c8e8f3db909ba612d7dbcfc0303e1038c. Change 0115 verifies the new active dispatcher on the next governed merge and restores automatic Pages dispatch.
