# Independent rear-board correction profiles

Continue issue #10 after PR #113: check the actual design, not repeated surface sampling.

- Original STEP and corrected STEP remain pinned and independently imported.
- Original stock is 844 × 374 × 9 mm; corrected board has two 50 mm deep, 202 mm high side notches with R20. Explicit line/arc boundaries verify candidate, historical stock and corrected STEP separately.
- Historical migration evidence (run 47573712942) remains recorded; no new claim of a sampled region comparison. Current acceptance requires unique mismatch, exact recorded signatures, complete boundary and separate corrected reference. The old sampled correction remains available for contracts without profiles.
- Distinguish coplanar side faces by centroid as well as normal, plane and area.
- Independent local OCCT construction by subtracting two rounded solids, and STEP roundtrip: original 2,840,904 mm³, corrected 2,662,194.266447077 mm³, two removed regions each approximately 89,354.86677646 mm³. Both actual and imported boundaries passed.
- Native qualification required before integration. No change to model, tolerance, reference assets, or parameter coverage.
