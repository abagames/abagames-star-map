---
title: "LOCK ON TO ALL OF THEM — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=rqvL"]
status: draft
updated: 2026-10-13
---

# LOCK ON TO ALL OF THEM — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。mouseで地上の砲台と照準を同時に動かす。照準が重なったenemyへ自動で誘導missileが飛ぶ。命中したenemyは落ち始め、落ちきる前にlockし直して当てるたび1点ずつ高くなる（最大10）。砲台がenemyか弾に触れると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。共通処理は実行時に読み込むmgl0_13.swfにあり、API名の合うMGL GitHub revision 5e34020で読んだ（SWFは未保存、版の一致は未確認）。投稿当時のSWFとの同一性・実行・戦略は未確認。R.getはw/0x7fffffff（wはInt）で乱数の値域は未検証。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-fcf67559-standard.json](flash-fcf67559-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
