---
title: "undermine — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=bv3w"]
status: draft
updated: 2026-11-05
---

# undermine — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。積まれたblockの下側を撃って崩す。落ちたblockは落下の速さに応じて点数値が増え、画面の左端から流れ出た時に加点される。blockに潰されると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-f20b933b-standard.json](flash-f20b933b-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
