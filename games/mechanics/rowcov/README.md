---
title: "rowcov — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/rowcov"]
status: draft
updated: 2026-11-05
---

# rowcov — メカニクス記録

保存commitのHaxe sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。四角い開口が奥へ続く中を自動で前進し、mouseの位置で視点を上下左右へ加速して開口の内側を通る。外へはみ出すと押し戻されてshieldが減り、shieldは少しずつ戻る。点は進む速さに応じて毎update入る。shieldが尽きると終了。 保存commitのHaxe sourceを読解した。Random/Away3D/three.js/NMEの内部、乱数の値域、配信物（Flash/HTML5 build）との同一性・実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [haxe-5b2c5e76-standard.json](haxe-5b2c5e76-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
