---
title: "Cartographer's Expedition — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/solitaire-forge/tree/90ce1174b2ac488324dd569e1910b75923853cbf/src/games/cartographers-expedition"]
status: draft
updated: 2026-10-13
---

# Cartographer's Expedition — メカニクス記録

保存commitのsourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。5×5に裏向きで並んだcardの四隅にAceが隠れている。表のcardを起点に、同じsuitか同じ数字の手札を使って隣の裏のcardを開いていく。10/J/Q/Kを起点にするには同じ数字の手札が要る。開くたびと交換のたびに山札が減り、山札が尽きると負け。4枚のAceを全て開けば勝ち。得点はない。 保存commit 90ce117のsolitaire-forgeのgame別directoryを読解した。画面側（main.ts）は入力と状態更新の箇所だけを読み、描画/演出/tutorial、ai.tsとsimulator.ts、共有のtypes/card view、配信物との同一性・実行・戦略は未確認。 setupGame（配札と中央cardの引き直し）は読んでおらず、配置の説明はREADMEによる。

| Path | Status | Summary |
| --- | --- | --- |
| [web-b09a8762-standard.json](web-b09a8762-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
