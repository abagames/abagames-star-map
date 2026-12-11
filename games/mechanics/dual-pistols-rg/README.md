---
title: "DUAL PISTOLS RG — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=ilHX"]
status: draft
updated: 2026-10-13
---

# DUAL PISTOLS RG — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。W/A/S/Dで動きながら左のpistolを、矢印で右のpistolを向ける。2丁の射線が同時に同じ色の別々のballを捉えた時だけ撃てる。同じ色を壊し続けると点が倍々になり、itemを取ると全ballの色が入れ替わる。ballに触れると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。共通処理は実行時に読み込むmgl0_12.swfにあり、API名の合うMGL GitHub revision 1432398で読んだ（SWFは未保存、版の一致は未確認）。投稿当時のSWFとの同一性・実行・戦略は未確認。R.getはw/0x7fffffff（wはInt）で乱数の値域は未検証。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-70f7f283-standard.json](flash-70f7f283-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
