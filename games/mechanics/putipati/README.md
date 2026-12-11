---
title: "PutiPati — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/ww/putipati.html"]
status: draft
updated: 2026-10-20
---

# PutiPati — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。ballをつぶすaction（WonderSwan Color、縦持ち）。Y/Xの方向keyで左右2本のbarを動かし（押し直すほど加速）、ballを2本で挟むか壁へ押し付けてつぶす。つぶすと大きさに応じた点が入り、同じ色を3つ続けると100点から倍々で最大1600点のbonus。つぶしたballのinkが画面を汚すので、A/Bのwiperで拭く。全ballをつぶすと残り時間のbonusで次の面、時間切れでgame over。全16面。 公式page配布のsource zip（putipati1_12.zip）のC（gamemng/ball/man/stagemng/frag/attrcmngの該当部）と配布readmeを読解した。16面の配置data（stagedta.h）の個々の内容、bar同士の衝突と壁の細部、描画、WonderSwan Color実機での実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [wonderwitch-1-12-c13f2277-standard.json](wonderwitch-1-12-c13f2277-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
