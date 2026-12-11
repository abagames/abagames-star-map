---
title: "fukuro — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/piece/fukuro.html"]
status: draft
updated: 2026-10-20
---

# fukuro — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。袋叩きにされるaction（P/ECE）。方向keyで棒人間を動かし、A/Bのパンチで近くの1人を吹き飛ばすと1点（倒れはしない）。周りの人々は群れて囲みに来て、近づくとパンチしてくる。殴られると体力gaugeが1/4減り、尽きると終わり。動かずパンチもしなければ少しずつ回復する。人数は時間とともに増え続ける。 公式page配布のsource zip（fukuro0_1.zip）のC（fukuroengine/hero/fukuro.cの該当部）と配布readmeを読解した。群れの動き（分離・整列・結束）の係数の細部、描画、P/ECE実機での実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [piece-0-1-d9c2a297-standard.json](piece-0-1-d9c2a297-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
