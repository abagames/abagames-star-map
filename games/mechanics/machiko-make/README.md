---
title: "Machiko Make — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/mckm.html"]
status: draft
updated: 2026-10-20
---

# Machiko Make — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。スタイラスで動かす点に、ひもでballがつながっている。ぐるぐる回してballを振り回し、ひもを点に巻き付ける。全てのballが同時に巻き切ると1回で、ひもはばらける。3回ごとにballが増え（最大4）、10回巻くと終わり、かかった時間で級が決まる。失敗はない。 公式page配布のsource zip（mckm0_1.zip）のC（gamemanager/mckm.hの該当部）と配布readmeを読解した。ばね・空気抵抗・ball同士の衝突の数値の細部、級の名前（resourceの文字列）、描画、Palm実機での実行・戦略は未確認。経過時間は5 tickごとのupdate数×5で、表示はそれを1/100秒として扱う。

| Path | Status | Summary |
| --- | --- | --- |
| [palm-0-1-b7578fc0-standard.json](palm-0-1-b7578fc0-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
