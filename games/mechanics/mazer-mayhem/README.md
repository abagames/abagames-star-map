---
title: "Mazer Mayhem — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/xna/mm/index_e.html"]
status: draft
updated: 2026-11-05
---

# Mazer Mayhem — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。mazeの中でtankを動かし、撃つ向きを左右に回しながら、弾を撃つballを撃って膨らませ破裂させる。同じbuttonの押し始めはdashとgrenadeで、grenadeは近くの弾をitemへ変える。壊すと出る黄色いitemを集め、左右の旋回を同時に押すとhyperになって得点に倍率が付く。bossのballを壊すと次へ進む。弾に当たると予備を失う。 公式page配布のsource zip（Mm0_14.zip）のC#を読解した。採用範囲は自機/shot/grenade/bonus/ball破壊/hyper/得点/stage進行で、ballの種類と出現配置・turretの弾幕（Stage/Turret/Bullet.Set群）、maze生成、物理（PhysicsActor）、Padのkey割り当ての詳細、描画/音、配布binaryとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [xna-0-14-e564ed5e-standard.json](xna-0-14-e564ed5e-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
