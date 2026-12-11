---
title: "Noiz (WonderSwan) — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/ww/noiz.html"]
status: draft
updated: 2026-10-20
---

# Noiz (WonderSwan) — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。弾幕避け（WonderSwan、縦持ち）。X/Yの方向keyで回転するmarkerを動かし、両方を同時に押すとその向きへ加速する。markerの軌跡の線分が降ってくる線分の弾に当たるとmissで、同じlevelをやり直す。80 update避けると次のlevel。game overはなく、Palm版と同じ弾幕の組み合わせが続き、25 levelごとの到達時のmiss数を競う。 公式page配布のsource zip（noiz_ws0_62.zip）のC（gamemanager/noiz.c/titlemanagerの該当部）と配布readmeを読解した。弾幕の種類表と次levelの規則はPalm版（noiz1_0.zip）と同じ記述であることを差分で確かめた。各弾幕の形と乱数、描画、WonderSwan実機での実行・戦略は未確認。resetLevelのlvlTimeの減算は、Palm版と同じく直後のgotoNextLevelで80へ戻ると読める。

| Path | Status | Summary |
| --- | --- | --- |
| [wonderwitch-0-62-a091ccc4-standard.json](wonderwitch-0-62-a091ccc4-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
