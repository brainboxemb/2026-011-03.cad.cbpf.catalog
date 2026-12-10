# Change 0101 — Verification report planned versus recorded checks

Issue #348. Make the current report traceable to the owner specification and show declared parameter edit and edited reopen coverage for the requested profile, even when execution has not started or failed. Report selected model-specific tests separately from their recorded results. Do not change any CAD commands, expectations, verification selectors, persistence gates or publication policy.

## Checkpoints

1. Review the existing parameter verification, model test selection and verification path contracts.
2. Link existing owner specifications and independent expectation files, using exact source revision links in GitHub CI and local relative links otherwise. Link recorded nominal measurements when available.
3. Display planned and completed declared edits and edited assembly reopens, respecting the existing verification profile; report selected model test count only when actually resolved. Do not count shared edits twice or infer successful checks from missing evidence.
4. Extend existing unit fixtures for missing, partial and completed evidence and baseline/focused profile boundaries. Run build module tests and full Bolted Flange candidate; inspect actual report.
5. Integrate via /merge only after successful candidate checks; verify permanent gates.

## Status

Implemented owner-local specification and expectation links, local measurement links, declared edit/reopen coverage and resolved model-specific test coverage. Existing qualification rules unchanged. Initial exact candidate d91c030221a65b52d42d16b379a68fc7b9bf2fae run 48516309090: 298 build tests and full Bolted Flange passed (CAD 4.00 s, pipeline 19.82 s). Actual report links exact source specification and YAML, records 9/9 model-specific tests and 0/0 declared YAML edits/reopens. The flange's model-specific parameter edits remain reported separately. Final exact candidate 814a49359fe1a7cd89f7484cea99fe595ad1f53f run 48516575375 passed 298 build tests and full Bolted Flange (CAD 4.29 s, pipeline 16.51 s). Integrated DEV c9fbdcfb7f02ecab749d2ba45512fb6d9df387aa; permanent CI 48516809225, independent qualification 48516825885 (9/9 model-specific tests, CAD 4.15 s) and cleanup 48516813002 passed.
