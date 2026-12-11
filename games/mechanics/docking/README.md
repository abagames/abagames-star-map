---
title: "DOCKING — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/simple-game-actor"]
status: draft
updated: 2026-11-05
---

# DOCKING — メカニクス記録

保存commitのsrc/samples/docking/index.tsの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。pointerへ引かれて動くshipを、風に流されながら下で待つ一回り大きいshipの中央へ重ねてdockさせる。成功すると残りfuel×大きさが点になり、今度はその大きいshipを操作して次へdockする。中央からずれて触れる、fuelが尽きる、範囲外へ出ると終了。 保存sourceの読解による。配信物との同一性・外部library内部・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [web-7291c831-standard.json](web-7291c831-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
