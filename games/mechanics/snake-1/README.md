---
title: "SNAKE 1 — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-11
---

# SNAKE 1 — メカニクス記録

Tapで次の格子移動の旋回を予約する。$回収で1点と次step伸長を得て旋回方向を反転し、新しい$を最大2個生成する。体または枠への接触で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-1ed929b9-standard.json](web-1ed929b9-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
