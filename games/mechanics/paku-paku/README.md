---
title: "PAKU PAKU — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
---

# PAKU PAKU — mechanics record

Per-variant JSON following [the record rules](../README.md). Comparisons and the limits of the survey can be seen in [the pilot results and summary](../../../notes/history/mechanics-pilot.md). Read each JSON's coverage and survey_scope alongside.

Second-read the adopted main 15 slots against the original sources and confirmed the required items. No errors were found in the rules of main.js, and the previously unsurveyed parts on the crisp-game-lib 1.1.1 side were filled in: input combination (keyboard and pointer presses), score initialisation (0), and the difficulty formula (ticks/3600+1, applied to the speeds of the ship and ghosts and the power time). Evidence is c-second-core-20261020 and r2-* in the JSON. Individual keyboard/pointer correspondences, random distributions, running and strategy are unconfirmed.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-5f2086b-standard.json](web-5f2086b-standard.json) | draft | Keeps the target version and mode, 17 items, claims and evidence, and the survey scope. All 15 slots second-read / required items confirmed. |
