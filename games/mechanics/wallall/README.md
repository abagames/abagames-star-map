---
title: "WallAll — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=3bzD"]
status: draft
updated: 2026-11-05
---

# WallAll — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。mouse位置の箱で落ちてくる横長wallを避け、生存frameごとに1点。scoreに応じてwallが速く密になる。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-cfeb6842-standard.json](flash-cfeb6842-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
