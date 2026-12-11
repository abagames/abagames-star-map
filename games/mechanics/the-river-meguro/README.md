---
title: "The River Meguro — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java3d/river.html"]
status: draft
updated: 2026-10-13
---

# The River Meguro — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。円筒に巻かれた川が回り、boatは自動で進む。左右で川幅方向に動いて岩をよけ、bonusを取る。進むだけで点が入り、岩に当たると逆向きに跳ね返されてその間は点が入らない。1500 updateで終わり、scoreを競う。 公式page配布のsource zip（river1_0.zip）のJavaを読解した。入力UI（RiverUI）とJava 3Dの描画、Timerの実際の周期、実行、戦略は未確認。雑誌記事（JAVA PRESS Vol.7）のsampleを拡張した版で、記事本文は未取得。

| Path | Status | Summary |
| --- | --- | --- |
| [java-1-0-670fb8ad-standard.json](java-1-0-670fb8ad-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
