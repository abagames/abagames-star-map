---
title: "pwing — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=zKJB"]
status: draft
updated: 2026-11-05
---

# pwing — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。mouseの左右で画面中の棒を一斉に傾け、落ちてくるballを跳ね返して下端の得点区画へ導く。赤い十字の区画にballが入ると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-df0d7102-standard.json](flash-df0d7102-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
