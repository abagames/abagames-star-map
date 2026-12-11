---
title: "SLICK SLACK — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/slickslack"]
status: draft
updated: 2026-10-13
---

# SLICK SLACK — メカニクス記録

保存commitのsrc/index.ts・generator.tsの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。青いcrateを選んでdragすると、その方向へ壁か別のcrateに当たるまで滑っていく。全てのcrateを黄色の目標cellに載せるとstage clear。stageは逆向きに滑らせる手順で自動生成され、進むほど広く多くなる。scoreも失敗もなく、RESETでやり直せる。 保存sourceの読解による。配信物との同一性・外部library内部・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-db67a432-standard.json](web-db67a432-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
