---
title: "boxinbox — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=2D7T"]
status: draft
updated: 2026-11-05
---

# boxinbox — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。箱の中のplayerを重力で落としてgoalへ導く。playerの中には次の箱があり、同じmouseで全ての箱が同時に動く。goalへ近づくほど拡大される。13個全て解くと終了し、失敗はない。scoreは経過時間に比例して増える。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-7073f21d-standard.json](flash-7073f21d-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
