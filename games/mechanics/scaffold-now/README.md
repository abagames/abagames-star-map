---
title: "SCAFFOLD NOW — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/sn/"]
status: draft
updated: 2026-11-05
---

# SCAFFOLD NOW — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。往復する危険なblock clusterを落として足場へ変える同cellの役変更、jump/head-bump破壊、cluster接触と下端落下の終了、scroll距離加点とbonus連続取得値を区別。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-0dfed993-standard.json](flash-0dfed993-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
