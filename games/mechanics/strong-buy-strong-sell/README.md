---
title: "STRONG BUY STRONG SELL — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/sbss/"]
status: draft
updated: 2026-11-05
---

# STRONG BUY STRONG SELL — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。乱歩する価格のstockを2 buttonで売買する。newsが事前に見え到達時に価格速度を変える。所持金は総資産に比例して減り続け0で終了、加点は売買手数料の平方根。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-1b4300a8-standard.json](flash-1b4300a8-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
