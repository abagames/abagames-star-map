---
title: "VOLT KEEPER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.github.io/crisp-game-lib-12-games/volt-keeper/"]
status: draft
updated: 2026-11-05
---

# VOLT KEEPER — メカニクス記録

保存commitのmain.jsの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。飛び回るsparkは触れると残機を失うが、押して30 frameだけground状態になるとringの中のsparkを吸収してenergyと点にできる。その後45 frameは無防備。energyは常に減り、尽きても残機を失い、満杯を超えた分は点になる。地形のarrowやbumperを通ったsparkほど価値が高く速い。1 waveは時間で進み17 waveで終わる。 保存commit 8c71950のdocs/volt-keeper/main.jsを読解した。地形の型ごとの配置（FAMILIES/buildLayout/pickFamily）、壁反射と方向snapの詳細、演出/音、attractの自動操作、crisp-game-lib内部、配信pageとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [web-15c36d88-standard.json](web-15c36d88-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
