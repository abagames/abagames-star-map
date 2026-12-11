---
title: "D PISTOLS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# D PISTOLS — メカニクス記録

Tapで縦移動方向を反転して左右へ撃ち、保持で移動を遅くしながら四方向へ周期射撃する。射撃は倍率を減らし、敵撃破は倍率を増してから加点する。敵は中央で自機の現在位置へ向きを決める。撃破判定は自機接触終了に優先する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-36f45131-standard.json](web-36f45131-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
