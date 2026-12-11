---
title: "DIE IN EXTENDING — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=i2Cs"]
status: draft
updated: 2026-11-05
---

# DIE IN EXTENDING — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。弾を避けながら降ってくるbonusを集める（1個1点）。100点ごとに残機が1つ戻る（上限2）。difficultyは時間で上がり続け、被弾すると残機を失う代わりに下がる。残機0で被弾すると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-39452fb2-standard.json](flash-39452fb2-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
