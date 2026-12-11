---
title: "TR BEAM — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# TR BEAM — メカニクス記録

自動移動するUFOから保持で吸引線を伸ばし、通常球を回収する。離した球は横速度が増え、端へ送った危険球は通常球へ戻る。下降する非吸引球は上部帯で危険化する。危険球のUFO接触で終了し、再押下は倍率を戻す。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-6c9dde85-standard.json](web-6c9dde85-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
