---
title: "C TOWER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# C TOWER — メカニクス記録

保持で塔を上る速度を上げ、bonus壁の回収で上昇加点の倍率を増やす。通常の障壁に当たると旋回方向を反転して画面下へ押される。bonus壁は回収後もfloating個体として残るが、回収機能は失う。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-d0591d56-standard.json](web-d0591d56-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
