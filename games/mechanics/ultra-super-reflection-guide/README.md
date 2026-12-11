---
title: "ULTRA SUPER REFLECTION GUIDE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=lV2v"]
status: draft
updated: 2026-11-05
---

# ULTRA SUPER REFLECTION GUIDE — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。発射台の向きを左右で変え、buttonでballを撃つ。撃つ前は反射込みの軌跡が表示される。ballは点数付きのpinを壊しながら跳ね、1発の中で壊すほど倍率が上がる。画面は上へ流れ、発射台は残った最上段のpinの上へしか降りられず、上端の外へ出ると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-cd27ef7e-standard.json](flash-cd27ef7e-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
