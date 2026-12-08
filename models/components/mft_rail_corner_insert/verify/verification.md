# MFT Rail Corner Insert — design verification

## Design intent and independent basis

Retained original production STEP, translated +26.8 mm only in the verification document to the accepted local bottom datum. Independent volume derives from quarter-circle body minus notch entry/slot/semicircle, two retaining lips and lugs minus overlap, plus two concave root fillets. Lip/lug height is centered in the body, not fixed Z.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| MI-01 | One closed body, min (−18.25,−18.25,0), max (5.5,5.5,26.6), volume 6544.030830062914 mm³; errors ≤0.0001 mm/0.01 mm³. | Nominal and all edited states. |
| MI-02 | R18 outer quarter, R1.2 notch semicircle centered at (−9.3338095,−9.3338095), two R0.8 root quarter-cylinders at (0.8,−12.5),(−12.5,0.8); edited axial intervals center lip and lug. Eight internal cap positions follow body and feature heights. | Four cylinder and eight plane checks at nominal/edits. |
| MI-03 | Eight named mm inputs, PETG prototype 1.27 g/cm³, #30343B; retained native mirror/move/fillet witnesses. | Native table and presentation. |
| MI-04 | Original STEP 60d3707736ea6243d167d3044b3b696f681ac056, reference translation [0,0,26.8], limits 0.05 mm and 0.05 mm³, spacing 0.25 mm. | Full nominal comparison. |

## Coverage and limitations

Eight cumulative edits: notch length 9.5, radius 1.1, body height 26.4, lip 18, lug 12.5, root fillet 0.7, outer radius 18.1, notch entry 3.3 mm. Independent analytic volume table, bounds, cylinders, cap planes and presentation checked in each. Current Python tests do not save/reopen each edited state.

[Executable nominal contract](model.expected.yml) owns exact numeric expectations. Numeric tolerances are verification limits, not manufacturing tolerances. See [verification guide](../../../../docs/verification.md).

## Historical evidence

[Original record](../../../../docs/dhf/history/design/models/components/mft_rail_corner_insert/verification.md) ([original context](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5bf70a41f0212b3f150732ca377e9be79fe97250/models/components/mft_rail_corner_insert/verify/verification.md)), retained unchanged.
