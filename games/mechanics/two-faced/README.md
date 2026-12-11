---
title: "TWO FACED — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# TWO FACED — メカニクス記録

Tapで旋回方向を変え、保持で直進加速する。境界反射で左右のsideを切り替える。自機や軌跡でitemを回収し、伸びた軌跡の危険部分へ主headが触れると終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e795a24a-standard.json](web-e795a24a-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
