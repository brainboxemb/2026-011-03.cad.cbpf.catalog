# Change 0116 — Reconcile isolated EXP source

Issue #383. Start from historical EXP 122ec9e2055ef0308813921fadf8a3e650f93757. Transfer accepted shared infrastructure and the parked model inventory from DEV 018bb0f7224597e29bf2b345eb3cc852f2531575 without merging its history. Preserve historical EXP ancestry, the original CBPF S121 pin, and all files in the active Bolted Flange owner byte-for-byte. The existing EXP-only evidence documents and opt-in integration fixtures remain available.

## Rationale and acceptance

The historical catalog has 37 owners and obsolete source paths; current shared tests deliberately audit accepted names and dependencies. Reusing the accepted DEV baseline for the 32 parked owners avoids creating a divergent test implementation or renaming historical models individually. This is a parked inventory refresh, not a geometry authoring change or acceptance of those models at S121. The active experiment remains Bolted Flange; its model-local checks and independent expectations are unchanged.

1. Shared workflow/module/site source matches accepted DEV exactly, except preservation of historical opt-in fixtures. No new framework. The root configuration remains the exact historical EXP pin; build.yml uses the persistent explicit EXP selection of the five existing modules and Bolted Flange with full verification. Discover exactly one active owner.
2. All software module checks and the one full CAD variant pass at exact candidate source. No publication from PR. Review actual changed paths, ensure old experiment source and requirements unchanged, no other active owner.
3. Normal authorized squash from temporary branch to EXP through the deployed MAIN merge policy. Verify requested/event/checkout/live source SHA, exactly one active owner, full verification, isolated build/exp publication and stable Pages assembly including /exp/. Compare all sibling build trees and unchanged MAIN/DEV refs. Preserve old source history. Do not schedule independent DEV qualification.
4. Record results under #383; only close when actual published EXP provenance matches. No changes to DEV or MAIN in this candidate.

## Status

Candidate implemented using exact accepted shared infrastructure and parked catalog inventory, retaining all original active-owner blobs, root ci.yml, EXP-only historical records and integration fixtures. All 32 other owners explicitly parked. Candidate full one-owner qualification pending.

Actual first candidate CI 48554462058: all five shared software suites passed (531 passed, one skip), correct one-owner full selection. Build-plan resolver rejected the actual temporary EXP PR ref before runtime preparation. Shared fix Change 0117 / #388 prepared on DEV; transfer the exact candidate source/test blobs from 43a02142673ea794a3d6366f7cc47ace4d988b8f and qualify both branches. No EXP integration until shared DEV acceptance and actual EXP candidate pass. Active S121 source, model and expectations remain unchanged.
