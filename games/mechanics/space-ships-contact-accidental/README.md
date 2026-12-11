---
title: "SPACE SHIPS CONTACT ACCIDENTAL — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/ssca/"]
status: draft
updated: 2026-11-05
---

# SPACE SHIPS CONTACT ACCIDENTAL — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。攻撃手段はなく、追ってくるenemy ship同士をぶつけて消す。全滅でstageが進み、stageが保存される。出現直後のshipは同instanceが50 tick無害。得点はない。 MGLは旧API形式に合うGitHub revision 49f1e5fを参照（使用API名の存在で選択）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-65e2283e-standard.json](flash-65e2283e-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
