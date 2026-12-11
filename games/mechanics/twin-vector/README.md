---
title: "TWIN VECTOR — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
updated: 2026-10-11
---

# TWIN VECTOR — メカニクス記録

左右で5laneを移動し、上下で2層を選んで射撃する。層選択は既存shotを一度だけ別層へroutingし、shieldの背後へ運べる。敵本体撃破はroutingや移動直後hitで報酬が変わる。9roundをclearしてwin、被弾/敵breachでlifeを失い枯渇後終了。

固定engine/rounds全体とmain入力/entryの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-33bdc2fb-standard.json](web-33bdc2fb-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
