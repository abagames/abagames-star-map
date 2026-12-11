---
title: "TOTOGE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# TOTOGE — メカニクス記録

左右へ反転しながら落下し、Tapで上向き速度に切り替える。下降速度に応じたjump点と壁追加点がある。危険判定は旧位置から上向きに走査する透明glyphで行い、針の内部位置と表示位置を区別する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-cebe88c8-standard.json](web-cebe88c8-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
