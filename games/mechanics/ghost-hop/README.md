---
title: "GHOST HOP — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
updated: 2026-11-05
---

# GHOST HOP — メカニクス記録

Tapで5つの動く着地点を順に跳ぶ。跳躍中だけ弾接触で終了し、着地で旧倍率分を加点して倍率が倍増する。倍率は待機中も減衰する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-a0912063-standard.json](web-a0912063-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
