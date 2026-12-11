---
title: "SKI GAME — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=dQaQ"]
status: draft
updated: 2026-11-05
---

# SKI GAME — メカニクス記録

保存ページ埋め込みAS3の主要ルールを型付き接続、全15項目第二読/必要項目確認済み。文字gridを上へ流れてくるgateの開口を、mouseへ向かって滑るplayerで通り抜ける。scroll 1 stepごとに1点、gateの文字に触れると終了。 wonderfl投稿の保存ページ（wa.zozuar.org）に埋め込まれたAS3 listingを採用。投稿当時のSWFとの同一性・実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-a11a3a85-standard.json](flash-a11a3a85-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
