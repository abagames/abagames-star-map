---
title: "UD CAVE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# UD CAVE — メカニクス記録

保持で左右逆向きの2つの自機を同時に動かし、逆方向へ流れる洞窟の壁を避ける。金は回収時に倍率を増やす。得点は壁の生成時に現在倍率を加算し、片方の自機でも壁へ触れると終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-f26d8881-standard.json](web-f26d8881-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
