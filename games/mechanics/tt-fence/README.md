---
title: "TT FENCE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# TT FENCE — メカニクス記録

自動で向きを選ぶ4歩の形を押下で置き、外周から届かない空きを囲むと周囲の占有を消して得点と損傷回復を得る。配置・重複・時間で損傷が増える。爆発maskの数を占有セル消去数と同一視しない。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-9d442c3a-standard.json](web-9d442c3a-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
