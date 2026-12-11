---
title: "Noiz (Palm) — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/noiz.html"]
status: draft
updated: 2026-10-20
---

# Noiz (Palm) — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。ペンで遊ぶ弾幕避け。スタイラスで画面をなぞり、その線分が降ってくる線分の弾に当たるとmissで、同じlevelをやり直す。80 update当たらなければ次のlevelで、levelが上がると弾幕の種類が替わり、やがて複数の弾幕が重なる。game overはなく、levelとmiss数は保存され、25 levelごとの到達時のmiss数を競う。 公式page配布のsource zip（noiz1_0.zip）のC（gamemanager/noiz.cの該当部、curtainmakersは一覧とaimFire）と配布readmeを読解した。24種の弾幕生成関数の個々の形と乱数、描画、Palm実機での実行・戦略は未確認。resetLevelはprefData.lvlTimeを2減らすが、直後のgotoNextLevelがlevelStatus.lvlTimeをLEVEL_TIME(80)に戻すので、levelの長さは常に80 updateと読める。

| Path | Status | Summary |
| --- | --- | --- |
| [palm-1-0-9fb2de51-standard.json](palm-1-0-9fb2de51-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
