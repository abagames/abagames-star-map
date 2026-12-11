---
title: "WIPER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# WIPER — メカニクス記録

自動往復するワイパーを押下で反対側の指定角度へ移す。雨粒は近い上側の粒へ吸収されて大きくなり、サイズに応じて速く落ちる。拭取りでサイズ由来の得点を得て、未処理の粒が下端を越すと終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-1a353841-standard.json](web-1a353841-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
