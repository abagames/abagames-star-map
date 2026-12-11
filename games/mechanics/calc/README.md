---
title: "CALC +-*/ — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/cp/"]
status: draft
updated: 2026-11-05
---

# CALC +-*/ — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。積まれた数の上2つへ方向keyで四則演算を適用しtargetを作る。undo可。上から伸びる赤barがstackへ届くと終了、正解時の残り隙間が点。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-1d1346aa-standard.json](flash-1d1346aa-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
