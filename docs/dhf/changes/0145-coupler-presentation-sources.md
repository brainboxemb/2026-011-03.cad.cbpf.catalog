# Change 0145 — Show shared HUB75 coupler sources

Step0045, #415. Base DEV `34f7b4791132992a2feb7782b49adf2a3cf2f977`. The mounting module introduced by Change 0140 and extended by 0144 is a required source dependency of all ten public couplers. The reference-feature module is shared by all three families but was missing from the Center supplementary file list.

## Objective and acceptance
Declare both shared modules once in root model.yml source_files, retain appearance and dimension files, preserve each variant's own family and tube dependencies, remove redundant variant declarations of the reference module. Explain that the screw seat, locating pad and pin, and optional rear blind holes use dimensioned revolved sections. No CAD source, reference, tolerance, variant ID, pin, pipeline or renderer change. Run the existing Pages tests; after permanent DEV publication check all ten rendered pages for both shared source tabs and actual code content. Preserve normal DEV gates; no MAIN promotion.
