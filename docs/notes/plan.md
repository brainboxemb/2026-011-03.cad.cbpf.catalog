# EXP work plan

This branch is the isolated i004 CI and build experiment
([issue #177](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177),
[Change 0020](../dhf/changes/0020-i004-isolated-ci.md)).
Normal CAD deliveries and functional step identifiers belong to the
[current DEV plan](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/notes/plan.md).
Do not duplicate or change that plan here.

## Remaining work

1. Review the [proposed production configuration](../dhf/architecture/i004-ci-comparison.md)
   and the explicit TEST publication authorization policy with the maintainer.
   Both proposed production workflows remain frozen.
2. After approval, start a separate acceptance change from then-current DEV.
   Transfer only the reviewed infrastructure, reconcile new shared changes,
   preserve its models, test contracts, pins and normal integration gates.
   Do not merge the EXP tree, its activation flags or its one-job workflow.
3. Restore only the 32 owners temporarily parked by Change 0021 (#178) when
   explicitly authorized. Check the intended inventory against the 33-owner,
   52-case (49 public) previously qualified selection. Keep the existing
   publication and promotion freeze until the intended catalog passes full
   qualification at the exact accepted source and toolchain.
4. Approve the production activation sequence. MAIN must contain the reviewed
   stable publisher and Pages renderer before enabling the new TEST/Pages
   dispatch. Publish only accepted complete DEV/MAIN scopes and the requested
   review scope. All source integrations use the normal PR and /merge policy.
   The outstanding repository-level MAIN freeze limitation remains in #178.

## Experiment boundary

Only Bolted Flange is active on EXP; root ci.yml retains the S121 experiment
pin. Ordinary output is local `build/exp`. Publication is disabled. The
disposable transfer and paired timing tests use exact S128 DEV fixtures;
they are not release qualification. Use the opt-in commands in
[CI](../ci.md) only for their intended evidence. Do not rebuild the complete
catalog or keep adding experiment iterations merely to fill a work block.
The next production action requires an explicit reviewed acceptance
configuration. See Change 0020 and #177 for measured results.
