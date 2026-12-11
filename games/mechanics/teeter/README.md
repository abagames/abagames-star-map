---
title: "TEETER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# TEETER — メカニクス記録

Tapで全棒の傾きを反転し、落下球の目標位置を外端へ誘導する。床回収は点か棒数の増減を与え、追加棒の配置失敗も点になる。球が下へ出た時に棒が空なら終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-9efb7c12-standard.json](web-9efb7c12-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
