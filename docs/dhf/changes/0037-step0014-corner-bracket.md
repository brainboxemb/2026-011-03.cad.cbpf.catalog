# Change 0037 — Corner Bracket verification specification

Catalog step0014, issue [#226](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/226). Authorized 2026-12-09.

## Objective and acceptance

- Apply the accepted basic-model specification structure to the three existing variants. Preserve CB-01–CB-06, all 35 cumulative edits and their assertions, nominal YAML, CAD source code, reference blob and tolerances. Apply the accepted Change 0038 pattern: reuse nominal values from YAML in Python, keeping independent calculations.
- Describe dimensions, independent calculations, test cases and limits, including no edited-state reopen and no full-range claim. Retain the prior rejected reduction of the recurring sequence.
- List every retained reference file in its owner README; keep provenance.
- Select only Corner Bracket, retain process:false and the S128 dependency. Run full and regression using existing selection; verify documentation links and unchanged geometry/evidence. Follow merge policy and permanent DEV gates before final review.
- No new infrastructure, publication, MAIN, EXP or changes to other models.

## Status

Candidate regression passed [48257451279](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257451279) at `28fc97c77f7d852a5ff7be5bef6c3e7b40ca629b`. All 21 relative links resolve; CAD, expected YAML, Python tests, CI owner configuration and STEP blob are unchanged. Clarify exact face-area and parameter tolerances from the existing verification helpers before full qualification. No reduction of the 35 edit sequence. Initial full qualification [48257737814](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257737814) passed at `e661499d2ba744cf86d49ebadb1401431d84682a`. Work paused for Change 0038; resumed against DEV `41d850f0a32b5fb0a3006fbd186673ed7c092c8e` on 2026-12-09. The shared helper now reads each variant's nominal parameter values, volume and comparison limits from its matching YAML. The variant volume delta is algebraically equivalent to the original sharp-baseline calculation; nominal Fillet and Chamfer volumes match exactly at the stored precision. Sharp retains a fixed 4 mm sampling datum, not a model parameter. Per-seat axial centroid limits come from the matching YAML wall entries. No YAML, CAD, reference or activation change. Regression [48261086808](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261086808) passed at `ee9299524c2102f838b43d2b7cb52e72ab3c9999`: 35 edits, three variant tests, independent Fillet STEP comparison; CAD build and verification 46.31 s, total build pipeline 64.09 s, CI job 76 s. An independent arithmetic comparison of both volume formulas for all 35 states yielded zero difference at double precision; final expected volumes Sharp 39601.56626290626, Fillet 39741.86092597416, Chamfer 39927.64538498802 mm³. All 21 relative links resolve. Final full qualification pending.
