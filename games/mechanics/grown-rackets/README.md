---
title: "GROWN RACKETS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=3IhI"]
status: draft
updated: 2026-11-05
---

# GROWN RACKETS — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。dragで好きな場所・向き・長さのracketを置き（clickで消せる）、上から降るballを跳ね返して、流れてくるtargetへ当てる。ball 1個ごとにtargetが縮んで1点、壊すと時間で下がる点が入る。targetを壊せないまま左端へ逃がすと終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-1dd70f91-standard.json](flash-1dd70f91-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
