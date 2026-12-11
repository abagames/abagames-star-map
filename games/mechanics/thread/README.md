---
title: "thread — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/pixel-perfect-collider"]
status: draft
updated: 2026-11-05
---

# thread — メカニクス記録

保存commitのsrc/samples/thread.tsの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。pointerを動かした量が自機の大きさになる。大きいほど毎frame多くの点が入る（段階の2乗）が、落ちてくるenemyの間を通りにくくなる。当たり判定は画像のpixel単位。止まっていれば小さく安全だが点は入らない。接触で終了。 保存sourceの読解による。配信物との同一性・外部library内部・実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [web-be8d555b-standard.json](web-be8d555b-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
