# Change 0115 — Restore permanent Pages dispatch

Issues #178, #378 and #381. Base DEV c84f7152d39608023019e0d05da7123adce89500. Stable promotion #385 merged MAIN 7f2d8b38974e02d6f182c2e23d7dfa99ac52d80f; the accepted stable renderer is live in source. Exact permanent MAIN build 48550740400 passed 52 baseline cases using the exact promotion receipt, published build 58ddfc3c79a27e8436ead9b3e7ab87302df6d2f9. Stable Pages 48551318826 published gh-pages ffa10e8c8e8f3db909ba612d7dbcfc0303e1038c; actual MAIN, DEV and TEST manifests and architecture HTML verified from that tree. Direct public HTTP verification was unavailable to the agent; Hugo reports the existing missing home JSON layout warning.

## Objective and acceptance

Restore the original automatic Pages dispatch on successful ordinary permanent builds (MAIN, DEV, EXP) using the existing stable renderer only. No PR, failed build or independent qualification publication; no rolling TEST activation. No new job or script, no model, pin, verification or selection-policy change. EXP source remains historical and untouched until #383's separate controlled reconciliation.

1. Update the existing workflow condition and its existing boundary test; keep the exact-source guard, successful publisher and stable-only Pages permissions. PR explicitly selects CI/Pages tests, no CAD; permanent full impact remains unchanged.
2. Update the single architecture page, AGENTS, CI manual and live plan to reflect actual accepted stable publication and the candidate dispatch change. Record prior accepted evidence and actual remaining tasks.
3. Governed DEV merge after green candidate CI and read-only Pages. Verify active MAIN merge dispatcher actually passes the new merge SHA as workflow input, exact permanent checkout and independent result, generated 49 public variants, and successful automatic Pages assembly of MAIN/DEV/TEST with unchanged sibling scopes. Compare published manifest identities with exact source/build/renderer.
4. Keep #178 open until actual automatic dispatch works. Close #378 only with actual active default-branch dispatch evidence. No automatic EXP activation; #383 remains separate.

## Status

Implemented the existing permanent-build dispatch condition and strengthened workflow boundary tests. Updated architecture, manual and agent guidance; no executable code outside the existing YAML/test changed. Candidate CI and Pages verification pending.

Accepted: #386 exact candidate 01d3937a069b0e47bc95a10980dd1fdeca808fa9 passed CI 48552142145 (201 passed, one existing skip, no CAD) and Pages 48552141933. DEV merge 018bb0f7224597e29bf2b345eb3cc852f2531575; ordinary 48552370777 (52 baseline, CAD 81.80 s, pipeline 96.73 s), independent 48552398368 (52 full, CAD 396.29 s, pipeline 412.09 s) both checked exact requested/actual merged SHA. Build 6b15b7f83c16c5bbc2d463a9a9cd98b6e061687e, 49 public rows, unchanged MAIN and TEST scope trees. Automatic stable Pages 48552788158 published a9889f9caef02248a01eb0e66210d84f011c8775; all three actual manifests matched exact source/build/renderer. Merge-policy cleanup dispatch HTTP 500 occurred after successful merge/CI dispatch; existing cleanup sweep 48552528517 succeeded. No retry of merge. #178, #378 and #381 closed with evidence; #383 remains for EXP activation. Public HTTP independently unavailable; generated site verified.
