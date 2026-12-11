---
title: "LIE DOWN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# LIE DOWN — メカニクス記録

保持で伏せて岩を避けるが前進加速は止まる。穴の両側probeが触れると、保持中は後退し、非保持では落下を始める。周期的に現れる対象の回収で倍率を増し、押下で倍率を減らす。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-9c1520b5-standard.json](web-9c1520b5-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
