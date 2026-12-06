# Catalog handoff

Active repository: `brainboxemb/2026-011-04.cad.cbpf.catalog`.
Source history: `brainboxemb/2026-011-02.cad.solidcraft`, former exp lane.
Initial source baseline: `4b5288eb8c54f0a6b47a20b4704e11a11d3142be`.

Read [AGENTS.md](../AGENTS.md), [the current plan](plan.md) and issue #1 before
starting work. Use short-lived branches from dev, matching build.yml selection
and the mandatory /merge policy. Do not change the SCPF catalog.

The pinned S107 CBPF distribution is `cbpf`; normal models import public
`cbpf` APIs. Preserve independent geometry evidence and parked model states.
Do not add private API workarounds.

Use ordinary main/dev CBPF policy: baseline development builds, separate exact-SHA
full qualification, full stable promotion. Do not create another permanent exp branch.
After the cutover, resume the parked sheet-metal bracket and rail work, then
drawing integration.
