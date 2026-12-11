---
title: "rRootage — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
---

# rRootage — mechanics record

Per-variant JSON following [the record rules](../README.md). Comparisons and the limits of the survey can be seen in [the pilot results and summary](../../../notes/history/mechanics-pilot.md). Read each JSON's coverage and survey_scope alongside.

For all 4 modes, the adopted main 15 slots were second-read against the original sources (the records migrated to vocabulary 0.2). No errors were found in the per-mode rules, and the shared unsurveyed parts were filled in: 1 stage is 5 bosses (scenes 0–4), with STAGE CLEAR after the 5th. A boss's shield is 30000+scene×10000, and its form changes at about 30%. Boss fights have a 90-second time limit (bossTimer +17 per update, 90000); running out of time is not a miss and moves on with a defeat bonus of 0. The defeat bonus is larger the sooner, divided by the sum of that scene's kills and bombs + 1. The stage choice decides the rank. P pauses, and when bullets exceed 180 the whole processing slows. Bullets whose trail hits the ship disappear even while invincible. Per mode, added 10 points per bullet erased by NORMAL's bomb and the damage to the boss of the counter shots of IKA/GW (64/30). NORMAL/GW have required items confirmed; PSY/IKA have 1 item with a gap, the classification of the ship attribute color (ship.color) pending (a proposed attribute, awaiting the author's decision). The header defining STAGE_NUM and so on is not in the stored materials, and the concrete number of stages is unconfirmed. Evidence is c-second-core-20261020 and r2-* in each JSON.

### The author's direct statement

> PSY has no colour; grazing enemy bullets a set amount makes you invincible for a set time
>
> — The author's direct statement

Next, the author decided that the black/white attribute of IKA's ship and bullets (ship.color) is classified as configuration of vocabulary 0.2. This resolved the pending classifications of PSY/IKA. ship.color in the PSY record is placed in the same configuration as an internal value not changed by operation (fixed at 0), and the branch that proceeds to IKA's absorption processing while invincible is written separately as implementation behaviour, not the author's rule ((unverified) the intent and the effect on play).

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [windows-1a4e316-normal.json](windows-1a4e316-normal.json) | draft | Keeps the target version and mode, 17 items, claims and evidence, and the survey scope. All 15 slots second-read / required items confirmed. |
| [windows-1a4e316-psy.json](windows-1a4e316-psy.json) | draft | Keeps the target version and mode, 17 items, claims and evidence, and the survey scope. All 15 slots second-read / required items confirmed (the color classification is the author's decision). |
| [windows-1a4e316-ika.json](windows-1a4e316-ika.json) | draft | Keeps the target version and mode, 17 items, claims and evidence, and the survey scope. All 15 slots second-read / required items confirmed (the color classification is the author's decision). |
| [windows-1a4e316-gw.json](windows-1a4e316-gw.json) | draft | Keeps the target version and mode, 17 items, claims and evidence, and the survey scope. All 15 slots second-read / required items confirmed. |
