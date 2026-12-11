---
title: "SIGHT ON — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# SIGHT ON — メカニクス記録

自動照準の位置へTapで爆発を置く。敵は個別に保存した移動標的へ吸引され、爆発で倒すたび倍率が増える。発射は倍率を1へ戻し、標的を下へ押す。未命中の敵が下の境界を越えると終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-ec3e1cef-standard.json](web-ec3e1cef-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
