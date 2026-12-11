---
title: "PILEUP — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# PILEUP — メカニクス記録

横へ動きながらboxを置き、全体の積み上がりに応じて上昇する。落下板がboxを壊し、自機接触又は上端退出で終了する。板が下へ抜けると旧自機高度に応じて加点する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-f9d5d393-standard.json](web-f9d5d393-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
