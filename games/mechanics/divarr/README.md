---
title: "DIVARR — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# DIVARR — メカニクス記録

Tapで弾を発射し、次のTapで全弾を左右へ分裂させる。bomb撃破点は残存弾数、human着地は100点。human誤射またはbomb着地で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-373fb428-standard.json](web-373fb428-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
