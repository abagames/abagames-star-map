---
title: "BAROLL — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# BAROLL — メカニクス記録

Tapでjumpし、保持でscrollと重力を弱める。保持したまま着地すると自動再jumpする。barrelは落下後に転がり、glyph接触で終了する。保持中は距離加点0、放して走るとsqrt(difficulty)を加える。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-198233b8-standard.json](web-198233b8-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
