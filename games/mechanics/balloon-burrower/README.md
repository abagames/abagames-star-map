---
title: "BALLOON BURROWER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/bb/"]
status: draft
updated: 2026-11-05
---

# BALLOON BURROWER — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。cursor位置でのballoon破裂と爆風、直接操作できない黄ballの自動加速とballoonの押し合い、内包ballの放出、移動距離×ball数加点、端での消滅と全滅終了を区別。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-c508e8d9-standard.json](flash-c508e8d9-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
