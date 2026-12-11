---
title: "Noiz2 (PocketCosmo) — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java/noiz2_cosmo.html"]
status: draft
updated: 2026-10-20
---

# Noiz2 (PocketCosmo) — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。手のひらで遊べる弾幕shooter（PocketCosmo）。Java版と同じ規則を、スタイラスで自機を動かして遊ぶ。敵の正面に入るとhoming laserが自動でlockして壊し、周りの弾が緑の星に変わる。星を取り続けると1個の点が上がる。自機の軌跡が弾に当たると1機失う。10 sceneで1 stage、stage 1〜10とENDLESS。 公式page配布のsource zip（noiz2_cosmo0_21.zip）のJava（noiz2 packageのShip/BarrageManager/Bonus/HormingLaser/AttractManager/Noiz2と、bulletmlkxmlのBulletmlManager/BulletImplの該当部）と配布readmeを読解した。BulletMLの弾幕XML（zako/middle/boss）の個々の内容と解釈器、scene内の敵の出方の乱数、描画、PocketCosmo実機での実行・戦略は未確認。Java版とのShip/BarrageManager/BulletmlManagerの差分は表示色と弾幕fileの置き場所だけであることをdiffで確かめた。

| Path | Status | Summary |
| --- | --- | --- |
| [pocketcosmo-0-21-9b32dd97-standard.json](pocketcosmo-0-21-9b32dd97-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
