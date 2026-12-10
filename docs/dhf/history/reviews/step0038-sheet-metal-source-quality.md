# Step0038 — Sheet-metal source quality

Accepted on DEV on 2026-12-09; #133, Change 0065, PR [#315](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/315).

## Source and decisions

Replaced fixed flange/hem picks in Sheet Metal Bracket with public TOP+FRONT/BACK, TOP+RIGHT and TOP+LEFT selection. Full checks cover 20 bracket edits and 37 rail/assembly edits, nominal independent STEP, thickness reopen and bend checks. M8 noncomment/nonblank source lines unchanged; diagrams and positive-initial-pattern rule documented. Fixed-direction rail fold datum retained with previous evidence. No new library API, reference or parameter change. No rejected CAD candidate recorded.

## Acceptance evidence

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | 1d2d0635 / [48344272212](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344272212) | 5 cases, 57 edits passed |
| DEV primary | [48344878820](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344878820) | Passed |
| DEV impacted | [48344900420](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344900420) | Passed |

Qualified source `1d2d0635cff9a3f29d1aee5ee04e1baa40dc8a0e`; squash DEV `603e3b9bda05f8732f1ce32e33cdfd06ebd940d1`.
CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; SolidCraft 0.57.0.
CAD build and verification 87.01 s; total pipeline 98.19 s. Permanent DEV remains restricted to Bolted Flange; these owner tests were explicitly selected in the work branch. No reactivation or publication.

## Chronology

PR opened 16:04:00 UTC; squash 16:06:53 UTC. These are elapsed event timestamps, not measured active labor. No separate active-labor timing recorded.
