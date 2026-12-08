# Change 0018 — i002 assembly and subassembly verification contracts

Refs #168, Changes 0015–0017. Consolidate current verification contracts for assemblies and subassemblies, keeping actual design-specific independence (Wood LED V1/V2, MFT and HUB75 families). Preserve exact physical bodies, ownership, interference, edit and persistence expectations, reference sources and analytic profile proof. Existing V1/V2 requirement IDs and tables are authoritative; do not rewrite them from observed candidate geometry. Separate historic migration notes, keep source context links and document actual coverage and limitations.

Apply the same Python readability rules to model-owned behavioral checks and helpers; preserve existing REUSE_ASSEMBLY_EDITS mappings and native observation scope. No generic runner change, geometry change or weakened assertions. Review exact changed tree and qualification scope; full catalog and existing permanent gates remain the acceptance boundary. i002 review follows completed acceptance.

## Status

Accepted as part of i002 / PR #169, DEV 238bf59f. Full candidate and independent permanent DEV qualification covered all 52 active native cases. See the [i002 review](../history/reviews/i002-engineering-quality.md).
