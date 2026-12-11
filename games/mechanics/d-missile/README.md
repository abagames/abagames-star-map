---
title: "D MISSILE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# D MISSILE — メカニクス記録

短い押下・解放で最大3機を発射し、保持で全機を旋回させる。敵は分裂して親を停止させ、最初の子だけ親のIDを継承する。同IDの撃破cleanupと下端失敗を分け、待機発射台のblue判定も記録した。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-07a07b32-standard.json](web-07a07b32-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
