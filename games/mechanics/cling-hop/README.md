---
title: "CLING HOP — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
updated: 2026-11-05
---

# CLING HOP — メカニクス記録

Tapでflapし、落下中platform近接でclingする。cling中は継続得点、別platform取得時はobstacle数点。空中接触は対象破壊、cling中接触と下退出は終了。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-77b733cd-standard.json](web-77b733cd-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
