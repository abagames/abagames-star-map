---
title: "FLIPBOMB — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# FLIPBOMB — メカニクス記録

Tapの一frameflipでballを上へ打ち返す。cyan ballやpurple爆発がbombを消して点と連鎖倍率を増す。bombのblue接触または下退出で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e65fd7bb-standard.json](web-e65fd7bb-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
