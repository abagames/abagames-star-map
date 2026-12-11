---
title: "Noiz2 (Java) — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java/noiz2.html"]
status: draft
updated: 2026-10-20
---

# Noiz2 (Java) — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。browserで遊べる弾幕shooter（Java）。mouseで自機を動かし、敵の正面に入るとhoming laserが自動でlockして壊す。壊した敵の周りの弾は緑の星に変わり、取り続けると1個の点が上がっていく（逃すと半分）。自機の軌跡が弾に当たると1機失う。1000 updateのsceneを10重ねて1 stage（5番目に中型、10番目にboss）。stage 1〜10とENDLESS。弾幕はBulletMLのfileで足せる。 公式page配布のsource zip（noiz2_0_21.zip）のJava（noiz2 packageのShip/BarrageManager/Bonus/HormingLaser/AttractManager/Noiz2と、bulletmlkxmlのBulletmlManager/BulletImplの該当部）と配布readmeを読解した。BulletMLの弾幕XML（zako/middle/boss）の個々の内容と解釈器、scene内の敵の出方の乱数、描画、Java環境での実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [java-0-21-15f2ba9a-standard.json](java-0-21-15f2ba9a-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
