---
title: "BALLOON TARGET — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=ock7"]
status: draft
updated: 2026-11-05
---

# BALLOON TARGET — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。画面の下の区域でclickして押している間balloonが膨らみ、離すとmouseの動きの勢いのまま浮かんでいく。pinの間を跳ねながら菱形のtargetへ当てると、大きさの2乗に応じた点が入り、targetより下のpinが全て消える。膨らませ中にpinへ触れると割れる。pinが区域の線まで降りてくると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-5fe5157d-standard.json](flash-5fe5157d-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
