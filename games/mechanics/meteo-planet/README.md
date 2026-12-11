---
title: "METEO PLANET — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-11-05
---

# METEO PLANET — メカニクス記録

押下で惑星の周りを90度分進む目標を増やし、流星を避けながら黄色い報酬を回収する。自機の画面位置は固定で世界が回転する。報酬の大きさがそのまま得点になり、中心へ落ちた流星は消えるだけで終了しない。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-bd319692-standard.json](web-bd319692-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
