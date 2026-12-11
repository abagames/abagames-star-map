---
title: "carpieces — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=3A4Y"]
status: draft
updated: 2026-11-05
---

# carpieces — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。mouseへ集まる複数のcarは少しずつ大きくなり、30 frameごとに大きさぶん加点。流れてくるtreeは、十分大きければcarを壊し、小さければ壊されてcarを半分ずつ2台に割る。全滅で終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-dbc178a1-standard.json](flash-dbc178a1-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
