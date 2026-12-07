# Original SCPF assembly reference

Byte-identical historical build e510a554cd7effb2f944bcf232b37a90fce4c2e0,
source repository brainboxemb/2026-011-02.cad.solidcraft, source f11194fff7f49c36d2eeecdca1a41e2384bd6cbe,
Forge v0.26.0, SolidCraft 0.50.0/runtime v0.3.8.
Original path main/models/simple-mft-assembly/model.step, blob
bd448bd374ceb9560e8eb011d239a93a6c8813a8 (1,077,769 bytes).
Original solidcraft.json command blob 62043d12408380a830bee7d4ba08ed3d52ada134.
Both copied unchanged, destination Git blob IDs verified. No regeneration claimed.

Five unchanged bodies must pass independent historical STEP comparisons.
The historical 519 mm left rail command explicitly requests five repeats
(command indices 77 and 101), but its retained STEP contains only one repeat.
The observed missing 16 cuts have exactly four repeat areas' volume
(2057.522646 mm³). Require all five native repeat groups, analytic volume,
16 missing-cut regions on the old side and no added material. The other
changed body is the current approved FlexBenchDog logo/Installed design; retain
the old comparison as diagnostic, require the independent component Installed
volume (11654.439532946024 mm³) and current logo surface checks, not a relaxed
historical STEP tolerance. No reference changes for future partial rail patterns.
