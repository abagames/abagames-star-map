---
title: "ATTT — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/attt.html"]
status: draft
updated: 2026-10-20
---

# ATTT — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。手を広げた指の間を順に指す遊び。スタイラスでマーカーのある指の間を指すと回数が増えてマーカーが隣へ移り、端で折り返す。手を指すとその場で終わり、300 updateで時間切れ。とり/ひと/ねこの手を選べる。 公式page配布のsource zip（attt0_1.zip）のC（gamemanager/attt/displaymanagerの該当部）と配布readmeを読解した。手の多角形の頂点表と当たり領域の塗り分けの細部、描画、Palm実機での実行・戦略は未確認。1 updateは5 tickごとで、秒への換算は機種のtick数に依存するため記録しない。

| Path | Status | Summary |
| --- | --- | --- |
| [palm-0-1-9718b337-standard.json](palm-0-1-9718b337-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
