---
title: "LASER WINDER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=pYeI"]
status: draft
updated: 2026-10-13
---

# LASER WINDER — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。laserは撃った後もshipの動きに合わせて全体が上下左右へずれるため、曲げて溝の奥へ通せる。blockの塊のcoreを壊すと塊ごと壊れ、残っていたblock数+1が点になる（blockを1個ずつ壊しても無得点）。照射は10 frameで充電が要る。塊はloopして溜まり、触れると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。共通処理は実行時に読み込むmgl0_14.swfにあり、API名の合うMGL GitHub revision 08bb16cで読んだ（SWFは未保存、版の一致は未確認）。投稿当時のSWFとの同一性・実行・戦略は未確認。R.getはw/0x7fffffff（wはInt）で乱数の値域は未検証。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-38768d03-standard.json](flash-38768d03-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
