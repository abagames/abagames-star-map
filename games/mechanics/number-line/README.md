---
title: "NUMBER LINE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# NUMBER LINE — メカニクス記録

押下で両行の域内数を選び、中央へ集めて差を得点と行間隔へ反映する。実装のoperandは各行最後に描画した残存値で、常に全選択数の数学的合計とは限らない。決済後も次のcleanupまで選択数は残り、両行が交差すると終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e61bf1b0-standard.json](web-e61bf1b0-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
