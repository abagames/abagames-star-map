---
title: "BOX SNAKE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
updated: 2026-11-05
---

# BOX SNAKE — メカニクス記録

保持で箱の内周に蛇を伸ばし、離すと尾が追いつく。蛇上の砲塔が自動発射し、長さと倍率に応じて敵球の撃破得点が増える。敵球との接触は、同時に弾へ当たって消えなければ終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-ffe38f41-standard.json](web-ffe38f41-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
