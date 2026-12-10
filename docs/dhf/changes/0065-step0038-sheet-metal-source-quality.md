# Change 0065 — Sheet-metal source quality

Step0038; #5, #133 A06. Base DEV 6dc163e4, CBPF S128.

## Objective and limits

Use the accepted S122+ public cardinal/Anchor selectors for the actual
Sheet Metal Bracket, replacing fixed XYZ picks. Explain the flat blank,
edge selection and bend order directly in code. Add the source diagrams
and valid-initial-pattern authoring rule to MountingRailM8 without changing
its executable expressions. No other sheet-metal geometry or API change.

## Checkpoints

1. Compare exact S128 library source fixture
   tests/integration/source/test_sheet_bracket_selection_source.py,
   accepted #5 handoff and current actual bracket.
2. Adopt TOP+FRONT/BACK, TOP+RIGHT, TOP+LEFT in the original sequence.
   Retain the source polygon, dimensions and native rule.
3. Add ASCII top view and comments to bracket; add folded/developed
   cross-section, pattern stations and initial-size comments to M8.
4. Full existing bracket suite and actual M8 consumers on same pin.
   Independent nominal STEP, 20 bracket changes and thickness reopen,
   four bends/allowances; M8 37 existing edits. No new test machinery,
   tolerance, reference, process flag or publication change.
5. Merge policy and permanent gates; report actual source changes.

Implemented cardinal top-edge selection in the actual bracket and source ASCII views in bracket and M8. M8 executable geometry is unchanged; only comments are added. Existing bracket verification text identifies the new selector contract, without changed tests or limits. Exact full qualification pending.
