---
title: "SIN CAR — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.kongregate.com/games/abagames/sin-car"]
status: draft
updated: 2026-11-05
---

# SIN CAR — メカニクス記録

公式配信SWFの逆コンパイルASの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。車は自動で左右へ正弦に振れ続け、mouseの上下でその振れの速さだけを変えられる。左右から交互に張り出す壁を、振れの位相を合わせてすり抜ける。進むだけで点が入り、bonusは続けて取るほど点が上がる。壁に当たると終了。 原ソースではなく、保存した公式配信SWFの逆コンパイルASを読解した。逆コンパイラが受け手を_temp_/§§と出力した式や欠落した局所変数の対象は(unverified)。共通層（Operationの記録/replay、Rand、描画/音/粒子）、実行、戦略は未確認。

著者判断（2026-10-22）：逆コンパイルで受け手や局所変数の計算を確定できない箇所は、元のソースや実行で確かめず、(unverified)を付けたまま確定とする（エージェントが示した3案のうち「1. 今のまま残す」を著者が選んだ：「1. で進めよ」）。ラベルは外していない。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

| Path | Status | Summary |
| --- | --- | --- |
| [swf-0c487627-standard.json](swf-0c487627-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
