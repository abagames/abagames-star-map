---
title: "SOROBAN FREAKS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/srbn.html"]
status: draft
updated: 2026-10-20
---

# SOROBAN FREAKS — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。そろばんゲーム。「ねがいましては」で天の珠を払うと1点。続いて「71円なり」のように金額が出るので、それまでの合計にそろばんの珠を合わせると2点（3桁の金額なら3点）。「円では」の後はまた払い直す。60秒で終わり、score/12でrankが決まる。EXPERTでは珠のヒントが4秒（400 tick）遅れて出る。 公式page配布のsource zip（srbn0_11.zip）のC（gamemanager/soroban/drawsorobanの該当部）と配布readmeを読解した。珠を指す位置と動かせる珠の範囲の細部（moveTopDama/moveBtmDama）、描画、Palm実機での実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [palm-0-11-c8948272-standard.json](palm-0-11-c8948272-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
