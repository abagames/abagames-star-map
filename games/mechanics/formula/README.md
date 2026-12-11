---
title: "formula — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=yztM"]
status: draft
updated: 2026-11-05
---

# formula — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。数式の曲線に挟まれた通路を、buttonで上下しながら右へ飛ぶ。浮かんでいる演算を取ると式が伸びて曲線の形が変わり、狭まっていた通路が戻る。scoreは式の文字数。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-290745c5-standard.json](flash-290745c5-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
