---
title: "Barrage Reactor — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/piece/br.html"]
status: draft
updated: 2026-11-05
---

# Barrage Reactor — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。四方八方から弾幕を浴びるshooter（P/ECE）。炉の中の自機を方向keyで動かし、A/Bで砲塔を回す。laserは自動で撃ち続け、炉の壁に沿って動く弾幕源と弾を壊せる。壊すと破片が出て、回収1個が1点。弾か弾幕源に触れると1機失う。時間とともに弾幕が強まり、1000点ごとに炉の形と攻撃が替わり、3000点ごとに1機増える。 公式page配布のsource zip（br0_1.zip）のC（gamemanager/ship/shot/seed/foe/frag/reactorの該当部）と配布readmeを読解した。BulletMLの弾幕pattern（bml_*.h）と解釈器（bmlmng/bmlprs）、rankから弾幕の速さ・変形の配分の細部、描画、P/ECE実機での実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [piece-0-1-1378e4cb-standard.json](piece-0-1-1378e4cb-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
