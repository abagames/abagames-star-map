---
title: "TYPHOON AVENUE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/ta/"]
status: draft
updated: 2026-11-05
---

# TYPHOON AVENUE — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。方向key加速のplayer台風、全台風の相互吸引/旋回、直径比較で変わる捕獲対象/危険の役、捕獲の加点と拡大、大型接触の縮小、全体rescaleと追従scroll、縮小/画面外終了を区別。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-688a497c-standard.json](flash-688a497c-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
