---
title: "BADDALION — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/bd/"]
status: draft
updated: 2026-11-05
---

# BADDALION — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。Hqを守るtank戦。enemyはlaserかexplosionで倒し、explosionの連鎖で点が上がる。blockは湧いて成長し固まる。playerは破壊されても再出現し、Hqが（自弾でも）壊れると終了。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-d9d0cea5-standard.json](flash-d9d0cea5-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
