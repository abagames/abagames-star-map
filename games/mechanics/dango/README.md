---
title: "DANGO — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-10-11
---

# DANGO — メカニクス記録

押下で串を伸ばし、上下に揺れる演算項を捕獲する。収縮で右へ運んだ項を式の先頭へ追加し、stroke終了時に評価して得点と串の補給へ変換する。待機串への接触と補給不足が終了原因。捕獲個体の付着と右退出による消費を分けた。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-4fcc6584-standard.json](web-4fcc6584-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
