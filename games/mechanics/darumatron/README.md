---
title: "DARUMATRON — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/darumatron"]
status: draft
updated: 2026-10-13
---

# DARUMATRON — メカニクス記録

保存commitのsrc/client/index.tsの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。だるま落としの形。左か右を押すとその側へ移って内向きに撃ち、同じ高さのdarumaを壊す。壊すと上に新しい段が足され、床が少し押し上がる。床は時間で沈み続け、沈みきると終了。幅の広いdarumaがはみ出した側に立っていると潰されて終了。darumaに付いたitemを取ると倍率が上がり、取らずに壊すと1へ戻る。 保存sourceの読解による。配信物との同一性・外部library内部・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-858b99e4-standard.json](web-858b99e4-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
