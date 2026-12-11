---
title: "Burger Stack — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/chat-craft-click"]
status: draft
updated: 2026-10-11
---

# Burger Stack — メカニクス記録

横移動するingredientをTapで落とし、plateと積んだingredientへ載せる。中心精度と連続精度で着地得点を変え、recipeを完成すると時間待ちで次burgerへ進む。recipe bonusとperfect bonusは終了時に加点し、下退出又は積み重なりのcenter差超過で終了する。

固定main/固有entry/local helperの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-fce1eb18-standard.json](web-fce1eb18-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
