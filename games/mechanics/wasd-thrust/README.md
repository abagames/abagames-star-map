---
title: "WASD THRUST — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=cUIn"]
status: draft
updated: 2026-11-05
---

# WASD THRUST — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。十字形の機体の四方にW/A/S/Dのbarがあり、keyを押すとそのbarが噴射して反対側へ進む。噴射のたびbarがずれて機体が回り出す。画面は下へ流れ続け、登った距離で加点、bonusは取り続けるほど高い。spikeに触れるか下端へ流されると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。共通処理は実行時に読み込むmgl0_1.swfにあり、API名の合うMGL GitHub revision 337f22fで読んだ（SWFは未保存、版の一致は未確認）。投稿当時のSWFとの同一性・実行・戦略は未確認。R.getはw/0x7fffffff（wはInt）で乱数の値域は未検証。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-fe27cea6-standard.json](flash-fe27cea6-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
