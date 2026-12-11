---
title: "Prooffall Cascade — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/ai-builds-games-humans-refine"]
status: draft
updated: 2026-10-13
---

# Prooffall Cascade — メカニクス記録

保存commitのGDScriptの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。3種類のglyphが積まれた10列の上を歩き、足元のglyphとそれにつながる同じ種類をまとめて消す（3個目から点が入り、多いほど2乗で増える）。下からは定期的に段がせり上がり、自分で起こすこともできる。列が満杯のまま期限を越えるか、足場を失って落ちると失敗。9999点で勝利。 保存commit d4771b9のdocs/games配下のGDScriptを読解した。描画/音/HUD/metrics、Godot engine内部、web build（配信物）との同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-9b17e12c-standard.json](web-9b17e12c-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
