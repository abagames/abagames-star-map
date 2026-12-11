---
title: "METEORITE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/zaurus/meteo.html"]
status: draft
updated: 2026-10-20
---

# METEORITE — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。keyboardで隕石を撃ち落とす迎撃game（Zaurus M1-E1）。keyboardのkeyの並びがそのまま画面上の照準の位置に対応し（Qで左上）、押したkeyの照準に入った隕石へlaserが飛んで壊す。隕石は上と画面の奥から迫り、lockしないまま地面に落ちるとLeftが1減って画面の隕石が全て砕ける。3回でgame over。隕石を出すほど速く密になる。 公式page配布のsource zip（meteorite0_21.zip）のC（gamemanager/meteo.c/meteo.hの該当部）と配布readmeを読解した。3D表示（GaModel）、key codeの表（keyPos）と画面の区画の個々の対応、Zaurus M1-E1実機での実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [zaurus-0-21-124fa52f-standard.json](zaurus-0-21-124fa52f-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
