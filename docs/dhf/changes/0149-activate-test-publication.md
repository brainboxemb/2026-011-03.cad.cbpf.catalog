# Change 0149 — Owner-authorized rolling TEST publication

Infrastructure i005 / #439. Maintainer explicitly authorized activation on 2026-12-12. Base DEV `16865faf83892ad8a8b60d1e20b41d1966c5364d`. Existing MAIN promotion #436 must finish before this change is integrated.

## Objective and limits
Activate the existing exact-artifact review workflow, not a second CAD pipeline. This repository is owned by a personal GitHub account. Only the repository owner may manually dispatch or rerun TEST publication on MAIN: both original actor ID and triggering actor login must match the repository owner. No collaborator or automatic PR publication. Keep the existing successful same-repository open DEV PR/run/attempt/artifact checks, trusted stable checkout, no candidate code execution, regular-file staging, complete DEV baseline, ordered review identity and fresh source guards. Dispatch the stable renderer only after successful publication. No model geometry, toolchain, acceptance criteria, permanent build or EXP behavior changes.

## Acceptance checkpoints
1. Update existing workflow boundary tests to verify owner-only and MAIN-only dispatch and successful Pages trigger. Run existing CI/build/Pages/merge-policy tests, including negative review identity and publication cases.
2. Integrate with repository /merge only after #436 has completed, then permanent DEV checks and normal promotion to MAIN. No direct workflow edits on MAIN.
3. First live review: #438 exact successful artifact for R22 Star Knob. Its candidate branch must mark this owner active for review; do not merge the unfinished model. Verify the generated TEST scope contains the 51 existing public models plus Star Knob, exact source and run identity, usable model downloads and matching rendered source. Verify MAIN/DEV/EXP output unchanged by TEST publication. A successful test suite alone is not proof of live publication.
