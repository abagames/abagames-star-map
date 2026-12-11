---
title: "Polarity Lasso Chain — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/ai-builds-games-humans-refine"]
status: draft
updated: 2026-10-20
---

# Polarity Lasso Chain — メカニクス記録

保存commitのGDScriptの主要ルールを型付き接続、全15項目第二読。自機は円周を自動で回る。押すたびに、その場所にbeaconを置き、同時に回る向きが逆になる。古いbeaconの近くに新しく置くと多角形が閉じ、中のsparkを捕まえて点になる。閉じた輪は2.2秒残り、後から入ったsparkでcomboが伸びる。赤いactive sparkに触れると終了。押すほどsparkが増える。beaconの順序付き配列の値型を現行語彙で表せず1項目不足。 保存commit d4771b9のdocs/games配下のGDScriptを読解した。描画/音/HUD/metrics、Godot engine内部（Geometry2Dの多角形判定を含む）、web build（配信物）との同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-f407d303-standard.json](web-f407d303-standard.json) | draft | 主要15項目第二読済み、不足slotあり。 2026-10-20著者判断の語彙0.3でbeaconの列を語彙0.3のvalue_type sequenceで表し、必要項目確認。 |

[上位の入口](../README.md)
