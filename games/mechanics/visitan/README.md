---
title: "VISITAN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.kongregate.com/games/abagames/visitan"]
status: draft
updated: 2026-10-22
---

# VISITAN — メカニクス記録

公式配信SWFの逆コンパイルASの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。自機はmouseの位置にそのまま付いてきて自動で撃ち続け、clickで撃つ向きを左右に切り替える。敵に当てるたび緑のbonusが出て、近くの敵弾をbonusへ変え、それが連鎖する。bonusは近づくと吸い寄せられ、大きいうちに取るほど点が高くshieldも少し戻る。得点はbonusだけ。弾や岩でshieldが尽きると終了。 原ソースではなく、保存した公式配信SWFの逆コンパイルASを読解した。逆コンパイラが局所変数の計算を落とした箇所（自機の射角の傾き量、sub shotの広がり、phaseごとの敵強度の基準値など）は(unverified)。採用範囲は自機/shot/弾/bonus/rock/phase進行で、敵の移動と弾幕の生成（ZakoSpec/ZakoMove/TurretSpec/Barrage）の中身、共通層、描画/音、実行、戦略は未確認。

著者判断（2026-10-22）：逆コンパイルで受け手や局所変数の計算を確定できない箇所は、元のソースや実行で確かめず、(unverified)を付けたまま確定とする（エージェントが示した3案のうち「1. 今のまま残す」を著者が選んだ：「1. で進めよ」）。ラベルは外していない。

| Path | Status | Summary |
| --- | --- | --- |
| [swf-30679fa8-standard.json](swf-30679fa8-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
