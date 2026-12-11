---
title: "CircleCycle — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=8MLE"]
status: draft
updated: 2026-11-05
---

# CircleCycle — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。stageごとに乱数で作られる円の編隊を、5秒の持ち時間のうちに壊す。親の円を壊すと編隊ごと消え、残り時間がそのまま点になって次のstageへ。被弾しても壊れないが、残り時間が半分になり吹き飛ばされる。時間が尽きると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-ba716f9a-standard.json](flash-ba716f9a-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
