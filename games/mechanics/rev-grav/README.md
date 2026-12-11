---
title: "REV GRAV — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.kongregate.com/games/abagames/rev-grav"]
status: draft
updated: 2026-10-22
---

# REV GRAV — メカニクス記録

公式配信SWFの逆コンパイルASの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。自動で右へ進む。jumpは着地までに2回、重力の反転は1回使え、床と天井を行き来して針・球・穴をよけながらgoldを全部集めると次のstageへ進む。stageは番号から生成され、生成時に自動の試走が通った所の障害が取り除かれ、その軌跡にgoldが置かれる。得点はなく、到達stageが保存される。 原ソースではなく、保存した公式配信SWFの逆コンパイルASを読解した。逆コンパイラが受け手を_temp_/§§と出力した式の対象は(unverified)。MGL内部（描画/音/粒子、A.scsの範囲引数の意味）、実行、戦略は未確認。

著者判断（2026-10-22）：逆コンパイルで受け手や局所変数の計算を確定できない箇所は、元のソースや実行で確かめず、(unverified)を付けたまま確定とする（エージェントが示した3案のうち「1. 今のまま残す」を著者が選んだ：「1. で進めよ」）。ラベルは外していない。

| Path | Status | Summary |
| --- | --- | --- |
| [swf-84025757-standard.json](swf-84025757-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
