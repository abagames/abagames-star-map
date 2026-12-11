---
title: "GEYSER HOP — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
updated: 2026-11-05
---

# GEYSER HOP — メカニクス記録

Holdで上昇し、下降中にgeyser topへ接触するとstomp得点/反発/ceiling後退。同個体は無害化し、踏まずに退出すると倍率を失う。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-8035cada-standard.json](web-8035cada-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
