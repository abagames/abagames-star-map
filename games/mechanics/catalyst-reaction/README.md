---
title: "Catalyst Reaction — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/solitaire-forge/tree/90ce1174b2ac488324dd569e1910b75923853cbf/src/games/catalyst-reaction"]
status: draft
updated: 2026-10-20
---

# Catalyst Reaction — メカニクス記録

保存commitのsourceの主要ルールを型付き接続、全15項目第二読。52枚のcardで遊ぶ1人用。場の1列へ手札を差し込み、左右の2枚と合わせて3枚が同じ数字か同じsuitなら3枚とも消える。そろわなければそのcardは場に残る。消えて隣り合った3枚がそろえば自動で消える。場を空にすれば勝ち、手札が尽きるか場が12枚で詰まると負け。得点はない。場の順序付き配列の値型を現行語彙で表せず1項目不足。 保存commit 90ce117のsolitaire-forgeのgame別directoryを読解した。画面側（main.ts）は入力と状態更新の箇所だけを読み、描画/演出/tutorial、ai.tsとsimulator.ts、共有のtypes/card view、配信物との同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-26a712e0-standard.json](web-26a712e0-standard.json) | draft | 主要15項目第二読済み、不足slotあり。 2026-10-20著者判断の語彙0.3で場のcardの列を語彙0.3のvalue_type sequenceで表し、必要項目確認。 |

[上位の入口](../README.md)
