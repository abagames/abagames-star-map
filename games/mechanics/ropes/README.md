---
title: "ROPES — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/one-button-for-all"]
status: draft
updated: 2026-10-11
---

# ROPES — メカニクス記録

Tapで床からjumpし、保持で空中の落下を緩める。地上で蓄えたscoreを次の着地後に精算し、ropeの赤phaseで立ったflagを使って以後の倍率を増やす。赤phaseflagは実際の自機通過を検出するものではない。rope接触で終了する。

固定main/TS/local ob helpersの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-5e7760bc-standard.json](web-5e7760bc-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
