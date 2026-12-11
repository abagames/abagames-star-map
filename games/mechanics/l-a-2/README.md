---
title: "L.A.2 — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/flash/la2/index.html"]
status: draft
updated: 2026-11-05
---

# L.A.2 — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。Life gameで増減するcellと、その上に乗るturretの弾をよける。Zを押すと汚染されたgliderが出て、Lifeの世代ごとに汚染が隣のcellとturretへ広がる。汚染されたcellは自機に無害で弾を消す。Zを離すと汚染されたcell・turret・弾がまとめて消え、同時に多いほど大きな点になる。汚染turretが無いと点にならない。 公式page配布のsource zip（la2_0_2.zip）のActionScriptを読解した。9種のbarrageのうち読んだのはNwayと共通のBarrage/BarrageStateで、残り8種の弾の出し方、Background/Shape/Letterの描画、音、配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-0-2-e2a2543c-standard.json](flash-0-2-e2a2543c-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
