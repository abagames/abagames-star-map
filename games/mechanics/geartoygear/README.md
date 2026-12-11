---
title: "GearToyGear — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/xna/gtg/index_e.html"]
status: draft
updated: 2026-11-05
---

# GearToyGear — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。管の中を奥へ進む3D shooter。自機は自動で撃ち、playerは断面を動いてよける。右triggerを押し続けると世界全体が速くなり、その速さに応じて得点倍率が上がる（速さ2で33倍）。当たると予備を失い速さは1へ戻る。300 frameごとに構成が変わり、7区間ごとにbossが出る。 公式page配布のsource zip（GearToyGear0_1.zip）のC#を読解した。採用範囲は自機/速度/得点倍率/stage進行/missで、敵と中型敵の動きと武器（Enemy/EnemyMotion/MiddleEnemy/Turret）、弾・laser・pillarの接触式、Padのkey割り当ての詳細、描画/音、配布binaryとの同一性・実行・戦略は未確認。敵の撃破点（敵100、中型1000）と弾/laser/pillarでのmissは2026-10-08の読解所見で、今回は呼び出し先（AddScore/Player.Destroy）だけを再読した。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [xna-0-1-df92956d-standard.json](xna-0-1-df92956d-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
