---
title: "THRUST STRAFE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
updated: 2026-11-05
---

# THRUST STRAFE — メカニクス記録

保持で上昇し、押下で下向きの炎を放つ。自機は自動で左右往復し、片翼欠損は物理を変える。欠損中の本体再接触で終了する。炎による撃破は無得点で、ミサイルを上端へ逃がした時に1点を得る。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-f34b456a-standard.json](web-f34b456a-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
