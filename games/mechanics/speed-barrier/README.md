---
title: "SPEED BARRIER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/sb/"]
status: draft
updated: 2026-11-05
---

# SPEED BARRIER — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。shipは速いと赤、遅いと青になり、同色のblockだけ体当たりで壊せる。異色は跳ね返され、流れるblockに下へ押し出されると終了。色を切替えて壊すとcombo倍率が上がる。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-8eea9874-standard.json](flash-8eea9874-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
