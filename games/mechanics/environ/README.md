---
title: "ENVIRON — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/ev/"]
status: draft
updated: 2026-11-05
---

# ENVIRON — メカニクス記録

公式掲載Main.hxの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。polyominoの壁を置いて空間を囲むと20 tick後に爆発し、周囲のblockを消す。加点は消したenemy block数×囲んだcell数×bonus倍率、左右端を使うと半分。blockが最下行へ届くと終了。 MGLはGitHub HEAD a999653を参照（短縮名aliasの存在を確認）。SWF build時のMGL版・配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-9c5b5a97-standard.json](flash-9c5b5a97-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
