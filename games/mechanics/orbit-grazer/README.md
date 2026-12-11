---
title: "ORBIT GRAZER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
updated: 2026-10-11
---

# ORBIT GRAZER — メカニクス記録

Tapで自動円運動の方向を反転し、近距離asteroidから毎frame得点。通常被弾で半径縮小、無敵中接触で対象破壊、中心接触で終了。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-df1c0ed1-standard.json](web-df1c0ed1-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
