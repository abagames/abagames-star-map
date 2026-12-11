---
title: "SNAKE SHIFT — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/snake-shift"]
status: draft
updated: 2026-11-05
---

# SNAKE SHIFT — メカニクス記録

保存commitのsrc/client/index.tsの主要ルールを型付き接続、全15項目第二読。文字画面のsnake game。方向を1回入力すると、壁か自分の胴に当たるか、itemと同じ行/列に並ぶまで一気に進む。itemを取ると点が入り胴が伸びる。itemの点は取るたび積み上がり、時間で減る。壁や胴に当たっても死なず、頭の4方向が全て塞がると終了。胴の順序付き配列の値型を現行語彙で表せず1項目不足。 保存sourceの読解による。配信物との同一性・外部library内部・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [web-8339a13a-standard.json](web-8339a13a-standard.json) | draft | 主要15項目第二読済み、不足slotあり。 2026-10-20著者判断の語彙0.3で胴の列を語彙0.3のvalue_type sequenceで表し、必要項目確認。 |

[上位の入口](../README.md)
