---
title: "Palm Adventure — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/pavg.html"]
status: draft
updated: 2026-10-20
---

# Palm Adventure — メカニクス記録

公式page配布sourceと同梱sample scenario、配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。Palm上のtext adventureの再生器。番号つきの項目にメッセージと最大4つの選択肢があり、選択肢の番号を押すと飛び先の項目へ移る。しおりを挟んで戻れる。得点・所持品・乱数はなく、終わりは選択肢の無い項目の文で示す（同梱sampleはGAMEOVERとHAPPY END）。scenarioはCSVから変換して入れる。 公式page配布のsource zip（pavg1_02.zip）のC（pavg.c/pavg.h）、同梱のsample scenario（sample.csv）と配布readmeを読解した。scenarioの内容は利用者が作るdataで、同梱sample以外のscenarioは範囲外。CSV変換tool（Java）、描画、Palm実機での実行は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [palm-1-02-d300f6af-standard.json](palm-1-02-d300f6af-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
