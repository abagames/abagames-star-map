---
title: "SPEARAIN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# SPEARAIN — メカニクス記録

保持で落下を遅くすると生成密度と自機の横速度が増える。解放又は低ratio閾値で落下ratioを逆数sqrtへ切り替える。端で反転するたび1点、黄色$の接触で残存object数を加点して全消去し、$がない赤槍接触では終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-abd5d110-standard.json](web-abd5d110-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
