---
title: "TWHOLS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# TWHOLS — メカニクス記録

Tapで横方向を反転しながら斜めに進む。動く壁への接触は縦方向を内側へ設定し、接触している毎frameに1点を加える。穴を通って上下へ出ると終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-7fe39657-standard.json](web-7fe39657-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
