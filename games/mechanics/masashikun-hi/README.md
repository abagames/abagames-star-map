---
title: "Masashikun Hi! — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/free/mas_e.html"]
status: draft
updated: 2026-10-20
---

# Masashikun Hi! — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読済み、必要項目に不足あり。落書きの棒人間の珍競技会（Windows）。mouseを素早く回して力を溜め、決まった瞬間に左clickする。かけぬけろ（凸凹の走路を走り、clickで跳ぶ）、とびばこ（踏切でclick、伸びる壁を止めて越える）、大岡（綱引き）、人投げ（回して45度で放す）、ファイヤー（崖から飛び込みtrampolineで跳ぶ）の5種目を通しで行い、各記録を最大20000点に換算して合計する。 公式page配布のsource zip（mas1_11e.zip）のDelphi source（mas_main/mas_formと5種目のunitの得点・入力・遷移の該当部）と英語readmeを読解した。各種目の中の物理（地形・跳躍・踏切板・綱・投げ・trampolineの計算）は主にreadmeの記述により、codeは入力の読み方と結果から点への式、種目の順と試技数を確かめた。描画、Windows実機での実行・戦略は未確認。

2026-10-20の補完で、人投げ（mas_hng）と大岡（mas_ook）の処理を読み、不足2項目を埋めて必要項目確認とした。人投げでは回転中、相手を自分と同じ絵・同じ位置で保持し、clickを離すと同じ位置変数のまま放物線で飛ぶ物になる（放す前に崖の端へ出ると自分も落ちるリングアウト）。大岡では真ん中の男を自分と相手が両側から持ち、両者の引きの差で動く。

| Path | Status | Summary |
| --- | --- | --- |
| [windows-1-11e-093490a9-standard.json](windows-1-11e-093490a9-standard.json) | draft | 主要15項目、全15項目第二読済み。2026-10-20補完で必要項目確認。 |

[上位の入口](../README.md)
