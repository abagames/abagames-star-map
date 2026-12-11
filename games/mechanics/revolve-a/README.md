---
title: "REVOLVE A — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# REVOLVE A — メカニクス記録

Tapで表示角方向へ移動し、近接node間の線に触れて連鎖消去を予約する。予約nodeは次updateに連番倍率で加点して消える。node接触は終了する。3線のcollision map上書き挙動を記録した。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読。14項目確認済み、近接node関係の分類1項目は保留。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c32e0ca5-standard.json](web-c32e0ca5-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 2026-10-20著者判断の語彙0.3で近接nodeグラフを語彙0.3の関係linked_toに分類し、必要項目確認。 |
