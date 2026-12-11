---
title: "ROLFRG — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# ROLFRG — メカニクス記録

Tapで横移動方向を反転し、回転する緑barを避ける。緑barは周期的に長くなって移動し、その周期と移動速度はdifficultyに依存する。毎updateに1点を加え、接触で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：難度変化burst-frequencyのtargetを、蛙の長さから長く伸びる間隔（frog-burst-interval、算出値）へ付け替え、directionをdecreaseにした（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-0c0f7da4-standard.json](web-0c0f7da4-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
