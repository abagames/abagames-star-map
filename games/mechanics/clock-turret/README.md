---
title: "CLOCK TURRET — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-11-05
---

# CLOCK TURRET — メカニクス記録

保持で時計の針を止めて両端から撃ち、離すと回転する。押下で次の回転方向が反転する。撃破で得点とコインを生成し、コインの針への接触で倍率が増える。敵は警告後に固定方向へ高速弾を撃ち、針への接触で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-74de890d-standard.json](web-74de890d-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
