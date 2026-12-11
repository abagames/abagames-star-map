---
title: "業平 / Narihira — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/narihira/index.html"]
status: draft
updated: 2026-10-13
---

# 業平 / Narihira — メカニクス記録

公式page配布sourceとapplet説明の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。自機は撃てず、mouseへ向かって動く。clickで白と黒を切り替え、同じ色の弾は吸収して数え、違う色の弾に当たるとmissになる（切り替えには15 frameかかる）。missしても続き、決まった距離を進むと終わって、吸収数と死んだ回数が表示される。得点はない。 公式page配布のsource zip（narihira_src0_03.zip）のJavaと、applet説明ページを読解した。BulletMLの解釈（ActionImpl/BulletmlUtil）、砲台（BatteryImpl）と各stageの定義XML、描画、applet（配信class）との同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [java-0-03-b89d3e94-standard.json](java-0-03-b89d3e94-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
