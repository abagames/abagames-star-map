---
title: "HOLE ESCAPE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=7riP"]
status: draft
updated: 2026-11-05
---

# HOLE ESCAPE — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。上下のwallの穴に隠れている間は安全。右を押すと通路へ出て自動で走り出し、次の穴で上か下を押して隠れると、走った距離の2乗に応じた点が入る。通路ではspikeが飛んでくる。左で引き返せるがその走行は無得点。左端へ流されても終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-e4652426-standard.json](flash-e4652426-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
