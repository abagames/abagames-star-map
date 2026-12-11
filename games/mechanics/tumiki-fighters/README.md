---
title: "TUMIKI Fighters — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
---

# TUMIKI Fighters — mechanics record

Per-variant JSON following [the record rules](../README.md). Comparisons and the limits of the survey can be seen in [the pilot results and summary](../../../notes/history/mechanics-pilot.md). Read each JSON's coverage and survey_scope alongside.

Second-read the adopted main 15 slots against the original sources and confirmed the required items. No errors were found in the existing record, and the following were added: falling fragments erase enemy bullets (the fragments remain); while pulling in with slow held, attached objects do not fire and do not take enemy bullets (the weapon and shielding roles of the same instance are removed and return); slow held fixes the firing direction; and continue after GAME OVER (credit 2, from the start of the same stage with score 0 and left 2). Evidence is c-second-core-20261020 and r2-* in the JSON. All enemies, all barrages, stage spawn tables, running and strategy are unconfirmed.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [windows-0-21-extra.json](windows-0-21-extra.json) | draft | Keeps the target version and mode, 17 items, claims and evidence, and the survey scope. All 15 slots second-read / required items confirmed. |
