---
title: "Chain Circuit Vault — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/ai-builds-games-humans-refine"]
status: draft
updated: 2026-11-05
---

# Chain Circuit Vault — メカニクス記録

保存commitのGDScriptの主要ルールを型付き接続、全15項目第二読。gridを動くと後ろにcableが延びる。方向keyを全部離すとpulseが前へ飛び、runeを通ると強化されて、通った先の汚染を浄化する（1個ごとに点が増える）。強化pulseを自分のcableへ当てるとcable全体が光って周囲をまとめて浄化するが、cableは最短へ戻る。汚染は時間とcableの長さに応じて広がり、踏むか盤面の8割を覆われると終了。cableの順序付き配列の値型を現行語彙で表せず1項目不足。 保存commit d4771b9のdocs/games配下のGDScriptを読解した。描画/音/HUD/metrics、Godot engine内部、web build（配信物）との同一性・実行・戦略は未確認。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

| Path | Status | Summary |
| --- | --- | --- |
| [web-e7fb1592-standard.json](web-e7fb1592-standard.json) | draft | 主要15項目第二読済み、不足slotあり。 2026-10-20著者判断の語彙0.3でcableのcell列を語彙0.3のvalue_type sequenceで表し、必要項目確認。 |

[上位の入口](../README.md)
