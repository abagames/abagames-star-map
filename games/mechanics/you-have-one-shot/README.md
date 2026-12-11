---
title: "YOU HAVE ONE SHOT — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.kongregate.com/games/abagames/you-have-one-shot"]
status: draft
updated: 2026-11-05
---

# YOU HAVE ONE SHOT — メカニクス記録

公式配信SWFの逆コンパイルASの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。左右に動き、1 stageに1発だけ撃てる。shotは敵を貫通して上へ抜け、その間敵はほぼ止まる。画面を出た時に敵が残っていれば失敗、全て消えていれば次のstageへ進む。敵は同じ軌道を位相違いで動くので、縦に重なる瞬間を待って撃つ。撃つまでは敵の弾をよける。得点はなく、到達stageが保存される。 原ソースではなく、保存した公式配信SWFの逆コンパイルASを読解した。逆コンパイラが受け手を_temp_/§§と出力した式の対象は(unverified)。MGL内部（描画/音/粒子、A.scsの範囲引数の意味）、実行、戦略は未確認。

著者判断（2026-10-22）：逆コンパイルで受け手や局所変数の計算を確定できない箇所は、元のソースや実行で確かめず、(unverified)を付けたまま確定とする（エージェントが示した3案のうち「1. 今のまま残す」を著者が選んだ：「1. で進めよ」）。ラベルは外していない。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [swf-f514c28a-standard.json](swf-f514c28a-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
