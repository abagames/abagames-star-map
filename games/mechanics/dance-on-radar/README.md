---
title: "DANCE ON RADAR — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=wi2E"]
status: draft
updated: 2026-11-05
---

# DANCE ON RADAR — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。自機はmouseの方向へ旋回し、遠いほど速く飛ぶ。buttonを押している間は向いた先の誘導missileをlockしつつmouseの動きで横滑りし、離すとまとめて迎撃missileを撃つ。1回の斉射で撃墜するほど点が倍々になる。被弾するとshieldが減り（時間で回復）、尽きると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-29576b35-standard.json](flash-29576b35-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
