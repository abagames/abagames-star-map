---
title: "Warp Chase Holdline — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/ai-builds-games-humans-refine"]
status: draft
updated: 2026-10-13
---

# Warp Chase Holdline — メカニクス記録

保存commitのGDScriptの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。機首を回し、押している間だけ前へ加速して慣性で滑る。攻撃はできず、追ってくる敵同士をぶつけて倒すと点と倍率が入る。敵のすぐ近くを通ると少し点が入り、倍率の減りが延びる。接触は1回だけshieldが防ぎ、shieldがない時は残機を失う。画面の端は反対側へつながる。README（単一衝突で終了・敵4種）と保存実装（残機制・11種）には差がある。 保存commit d4771b9のdocs/games配下のGDScriptを読解した。採用範囲は自機/接触/得点/倍率/残機/終了と敵の共通規則で、11種の敵それぞれの運動式とwave生成の詳細、描画/音、Godot engine内部とproject InputMap、web build（配信物）との同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-c949788b-standard.json](web-c949788b-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
