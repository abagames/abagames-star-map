---
title: "PORTAL J — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# PORTAL J — メカニクス記録

Tapで走査portalへの移動を始め、移動距離と倍率から計算した点をportal終了時に加える。gold回収は倍率だけを増す。支持床を失うと落下が始まり、下端または左端退出で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-48777ffa-standard.json](web-48777ffa-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
