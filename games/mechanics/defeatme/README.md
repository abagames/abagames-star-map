---
title: "DefeatMe — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=9ykQ"]
status: draft
updated: 2026-11-05
---

# DefeatMe — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読済み（14確認、記録配列の値型表現1slot保留）。stageをclearすると、その回の自分のshipが動きと発射の記録ごと敵になる。以後は過去の自分たち全員を倒す。被弾しても同stageからやり直せ、得点はない。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-a9b11bde-standard.json](flash-a9b11bde-standard.json) | draft | 主要15項目第二読済み、不足slotあり。 2026-10-20著者判断の語彙0.3で操作記録を語彙0.3のvalue_type sequenceで表し、必要項目確認。 |

[上位の入口](../README.md)
