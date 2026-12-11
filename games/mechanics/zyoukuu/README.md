---
title: "zyoukuu — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/zyoukuu"]
status: draft
updated: 2026-11-05
---

# zyoukuu — メカニクス記録

保存commitのHaxe sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。障害物が上下2層に並んだ空間を奥から手前へ流され、buttonで上の層と下の層を行き来してよける。層を移っている間は当たらない。bonusは続けて取るほど点が上がり、見逃すと戻る。層に着いた場所にblockがあると終了。 保存commitのHaxe sourceを読解した。Random/Away3D/three.js/NMEの内部、乱数の値域、配信物（Flash/HTML5 build）との同一性・実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [haxe-beb904a0-standard.json](haxe-beb904a0-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
