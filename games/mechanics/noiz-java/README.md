---
title: "Noiz (Java) — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/noiz_java.html"]
status: draft
updated: 2026-10-20
---

# Noiz (Java) — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。mouseで遊ぶ弾幕避け（Java applet）。mouseの軌跡の線分が降ってくる線分の弾に当たるとmissで、同じlevelをやり直す。しばらく避けると次のlevelで、levelが上がると弾幕の種類が替わり、重なっていく（Palm版と同じ規則）。game overも保存もない。 公式page配布のsource zip（noiz_java_src0_5.zip）のJava（GameManager/Noiz/LevelStatusの該当部）と公式pageを読解した。各curtainmaker classの弾幕の形と乱数、texture描画、appletの実行・戦略は未確認。配布されたapplet classとsourceの一致も未確認。resetLevelのlvlTimeの減算は、Palm版と同じく直後のgotoNextLevelで80へ戻ると読める。

| Path | Status | Summary |
| --- | --- | --- |
| [java-0-5-9213d63c-standard.json](java-0-5-9213d63c-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
