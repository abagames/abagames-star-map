---
title: "PROMINENT MOUNTAIN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/pm/"]
status: draft
updated: 2026-11-05
---

# PROMINENT MOUNTAIN — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。mouse位置で直下の地形columnを持ち上げ、直接操作できないcarを突き上げて跳ばす。空中距離×tick累計が着地で加点、横並びのwall接触で終了。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-312ce1d8-standard.json](flash-312ce1d8-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
