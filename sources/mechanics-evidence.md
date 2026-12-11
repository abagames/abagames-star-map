---
title: "Primary-source snapshot for the mechanics pilot"
type: source
tags: [sources, game, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89", "https://www.asahi-net.or.jp/~cs8k-cyu/windows/tf_e.html", "https://github.com/abagames/crisp-game-lib/tree/4042498623a174c30dc553acfcb11487eb888f51", "https://github.com/abagames/1x111/tree/2afae37919f5d8db9d98f6eb04fa61e966f0eda8"]
status: draft
---

# Primary-source snapshot for the mechanics pilot

**Deterministic snapshot.** It keeps the original bytes of selected fixed commits, distributions and fetched pages. The same fixed inputs and selected files regenerate an identical JSON. The selection of what to keep is fixed, and no hand-made interpretation of the rules is included.

[mechanics-evidence.json](mechanics-evidence.json) holds inputs (URLs, commits, archive hashes) and files (internal path, SHA-256, base64 of the original bytes). CRLF and encodings are not normalised. Whole distributions are not kept permanently; only the text that was surveyed is kept. The licences are included: PAKU PAKU's LICENSE.txt, rRootage's LICENSE.txt, and the end of TUMIKI Fighters' readme_e.txt. Executables are neither kept nor run.

## What was collected

- PAKU PAKU: the game itself, index.html, README.md and LICENSE.txt from crisp-game-lib-11-games at `5f2086b6d8bab3a544d5b4e244c29da451e0389c`. The index depends on crisp-game-lib@1.1.1. In the pilot the library itself was out of scope.
- TUMIKI Fighters: the English README of the official tf0_21.zip and the main D classes, the pad implementation, and the classes for drawing and the bullet-pattern rank. The official description page tf_e.html was also fetched. Not every stage setting, enemy setting or BulletML file was extracted.
- rRootage: the README, LICENSE and main C/C++ classes at `1a4e316f0791b16492597f502426352bcacd1f89`. Not a survey of all BulletML or of the generated bosses.
- The 4 works added in stage 1: the main.js of GROWTH / UP 1 WAY / THUNDER / FLIP O at the same crisp-game-lib-11-games commit. Original bytes kept.
- Shared dependency: crisp-game-lib v1.1.1 at `4042498623a174c30dc553acfcb11487eb888f51`: package.json, LICENSE.txt and the 8 modules main/input/collision/rect/letter/util/vector/loop. Byte identity with the CDN bundle is not confirmed.
- Matching the collected titles: src/gameList.ts of 1x111 at `2afae37919f5d8db9d98f6eb04fa61e966f0eda8`. It is for matching its 111 titles against the catalog, not a source that surveys all the rules of the collected versions.

From the pilot's 35 files it grew, after the stage 1 additions, to 50 files and 339,051 bytes. The bytes of the existing 35 files are unchanged. Adding the library and the collection list does not by itself turn the unsurveyed slots of the existing PAKU PAKU record into confirmed ones.

Documents, code and actual play are different kinds of confirmation. This is fetched material, not a record of observed play. Interpretations of the material go in [games/mechanics/](../games/mechanics/README.md), and survey decisions in [the pilot results](../notes/history/mechanics-pilot.md) and [the stage 1 survey record](../games/mechanics-stage1.md).

## Regeneration

It uses the existing local Git clones and the fetched archives and pages. The collector makes no external access. The concrete regeneration command used:

```sh
python3 scripts/collect-mechanics-evidence.py \
  --paku-repo <clone of abagames/crisp-game-lib-11-games> \
  --cgl-repo <clone of abagames/crisp-game-lib> \
  --one-x111-repo <clone of abagames/1x111> \
  --tf-archive /tmp/mechanics-tf0_21.zip \
  --rr-archive /tmp/mechanics-rrootage.tar.gz \
  --tf-page /tmp/mechanics-tf.html \
  --output /tmp/mechanics-evidence-reproduced.json
cmp sources/mechanics-evidence.json /tmp/mechanics-evidence-reproduced.json
```

Replace the `<clone of ...>` arguments with the paths of local clones. The Git clones must contain the commits above. Without the archives, fetch tf0_21.zip and `https://codeload.github.com/abagames/rrootage/tar.gz/1a4e316f0791b16492597f502426352bcacd1f89`. An HTTP page or a codeload recompression may change, so if an archive or page hash differs from the inputs, stop instead of regenerating it as the same snapshot. A fetch on another day makes a new snapshot.

Even after the temporary inputs are gone, the original text can be restored from the base64 of the stored files. `python3 scripts/check-game-mechanics.py` re-verifies every file hash. Verifying the snapshot alone is distinct from re-collecting from the external inputs and comparing.
