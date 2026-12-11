---
title: "REFBALS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-11
---

# REFBALS — メカニクス記録

保持で横移動する壁を加速し、増え続ける球を支える。球が壁に触れた各updateで1点と縦反転が発生する。いずれかの球が下へ出ると終了し、mainにはdifficulty依存の変更がない。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-3af8c5f6-standard.json](web-3af8c5f6-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
