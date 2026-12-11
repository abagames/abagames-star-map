---
title: "Nametry — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/ww/nametry.html"]
status: draft
updated: 2026-10-20
---

# Nametry — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。name entryを速く打つゲーム（WonderSwan）。X方向keyでカーソル人を歩かせると文字盤が動き、中央の文字をAで入力、Bで消す。右上の指定の3文字と一致すると、その時の「ランキング点数×順位」が加点される。ランキング点数は100000から刻々と減り、文字盤を歩く敵のカーソル人に触れると5000減る。0になると終わり。4つ入力するごとに文字盤とネームの種類が替わり、敵の出現が早まる。 公式page配布のsource zip（nametry1_01.zip）のC（gamemng/titlemngの該当部、entrytbl.hの表の大きさと種類）と配布readmeを読解した。文字盤の個々の配置、魚眼表示の描画、WonderSwan実機での実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [wonderwitch-1-01-a32c4fce-standard.json](wonderwitch-1-01-a32c4fce-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
