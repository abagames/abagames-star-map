---
title: "B CANNON — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# B CANNON — メカニクス記録

矩形周囲を歩き、Tapで方向を反転する。保持で停止して近い球の予測位置を狙い、counterが10の時に固定原点のropeを発射する。ropeは球を小さい2球へ分裂させ、十分小さい球を消すと残存球数に応じて得点する。群を消すと次の群が出現する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-9cafc53a-standard.json](web-9cafc53a-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
