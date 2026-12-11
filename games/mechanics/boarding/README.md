---
title: "BOARDING — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# BOARDING — メカニクス記録

最初の解放で生成を有効にし、保持で乗客を送り、以後の解放でtypeを反転する。反射板を経た回数が正しいgateの得点と回復になり、誤gateは減点とgate上昇を招く。gateが上端へ来ると終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-53df9bbb-standard.json](web-53df9bbb-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
