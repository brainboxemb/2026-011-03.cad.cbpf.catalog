# Star Knob — first-stage verification

## Model and dimensions

The turned blank is a single solid with a Ø28 mm stem, Ø44 mm head,
35 mm height, 16 mm straight head rim and R130 spherical crown.
Z=0 is the bottom face. No bore, scallops, fillets or chamfers are included.

## Checks

| Check | Independently expected result | Acceptance |
| --- | --- | --- |
| SK-01 | One closed solid; bounds X/Y ±22, Z 0–35 mm | 0.0001 mm |
| SK-02 | Stem R14 up to Z=17.124939024; head R22 from there to Z=33.124939024 | 0.0001 mm |
| SK-03 | Blank volume 36302.207523038 mm³ | 0.05 mm³ |
| SK-04 | One revolve from the radial profile | One operation |
| SK-05 | Saved document: head diameter 48, then crown radius 110; dependent heights and volume update | Same geometry limits |

The shared CAD runner measures the nominal body and cylinder walls.
`test_crown_and_diameter_edits` opens the saved model and applies the two
parameter changes; it independently calculates the expected geometry.

## Analytical volume

Let R be the crown radius, r the head radius, a the stem radius,
H the overall height and t the straight rim height. The spherical cap
height s = R − sqrt(R² − r²), and the shoulder height is H − s − t.
The blank volume is:

V = π[a²(H − s − t) + r²t + s²(R − s/3)].

The last term is the exact spherical cap volume. The drawing is the
dimensional reference; no independent finished-part STEP is available.
The scope is limited to this first construction stage.

The tutorial's initial sketch explicitly specifies a radial width of 22 mm.
The final plan view also specifies Ø54; its relationship to the later grip
profile is deferred and is not an acceptance requirement for the blank.
