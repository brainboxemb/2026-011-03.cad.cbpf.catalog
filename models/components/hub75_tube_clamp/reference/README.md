# HUB75 tube clamp — independent STEP assets

| File | Git blob |
| --- | --- |
| [female-reference.step](female-reference.step) | `ae29af7116eeab3f93a8fd2235d64115cbe2d098` |
| [male-reference.step](male-reference.step) | `5be75eb0da0f84723f413cdab84cdb99e9614bd9` |

## Retained authoring assets

| File | Git blob | Bytes |
| --- | --- | ---: |
| [Female SC](HUB75%20%E2%80%93%20losse%2010%20proefklem.sc) | `2ec361259cae9f3260ab545978624c1ff58d7bc7` | 163780 |
| [Female JSON](HUB75%20%E2%80%93%20losse%20%C3%9810%20proefklem.json) | `eb9c5d2cd3bbdd3bd6a586a96adefc38d37e7322` | 80757 |
| [Male JSON](HUB75%20%E2%80%93%20losse%2010%20proefklem2.json) | `6a4c6b53489faa7d78671b2b79c814f5c69c2dc7` | 106015 |

The Male SC container is recorded in SOURCE.md but is not retained here.
The recovered [parent source JSON](../../../subassemblies/hub75_display_frame_2panel/reference/hub75-screen-2panel-couplers-clamp.json) is also used for the Female entry chamfer; its original-upload digest is not verified.

Retained original authoring JSON and its source hashes are in
[SOURCE.md](SOURCE.md) and the independent replay script
[`../verify/reference-replay.py`](../verify/reference-replay.py).
These are the default Free female/male states, not Installed preload models.

The independent replay runs below used SolidCraft 0.54.1 and runtime
`ghcr.io/brainboxemb/cad-solidcraft:v0.3.11`, actual digest
`sha256:558ed1e01eee94607f0eb568dc2e37c77c1c66c4385a3f90a8d5cdb551ab5039`
observed in their CI logs. Dates are UTC run start/end, not invented export
timestamps. Exact diagnostic source and configuration live at each linked
source commit. Fresh replay in this cleanup has not been executed.

Exact export/verification run:
[47442243087](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47442243087)
(2026-12-04 22:54:16–22:55:05 UTC), source
[070efdd7edc953659281c7dc18e7cd0a74fc1fc2](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/070efdd7edc953659281c7dc18e7cd0a74fc1fc2),
Forge DEV S87 `abb0397c27a4c86a462d7445e0deb053665ab5f3`,
[artifact 15897697248](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47442243087/artifacts/15897697248).
The job failed its separate STL mesh acceptance after both default STEP blobs
had been explicitly verified (female 112684 bytes, male 51345 bytes).
Do not call that entire run green. Subsequent mesh acceptance and geometric
contract are documented in [verification.md](../verify/verification.md).

Retrieve exact bytes with `git cat-file blob <git-blob> > /tmp/reference.step`
(Bash), check with `git hash-object`. To regenerate, check out the exact
historical source above with Python 3.12 and the pinned Docker runtime, run
the original build selection (namespace exp, owner hub75-tube-clamp), and
retain the independently produced defaults. Use its original diagnostic
hook/replay and model configuration, not the current candidate.
Never overwrite the retained fixture.
