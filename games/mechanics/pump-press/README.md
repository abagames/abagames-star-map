---
title: "PUMP PRESS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# PUMP PRESS — メカニクス記録

Tapで敵を膨らませる単一shotを撃ち、保持で前進速度を上げる。shotでrocketを発動すると敵を圧縮して運び、左閾値退出で圧縮数の三角数点を確定する。無膨張敵の中線への自機接触は終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-b936502d-standard.json](web-b936502d-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
