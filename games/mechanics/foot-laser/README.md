---
title: "FOOT LASER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-11-05
---

# FOOT LASER — メカニクス記録

押下で跳躍・二段跳躍・急降下を使い分け、保持で落下を緩める。空中では足元の光線で敵を消し、着地まで倍率を伸ばす。紫の脈動表示と機能光線は別。接触時のrewind呼出しは指定engineの既定設定で終了へ進む。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-fa7c2bca-standard.json](web-fa7c2bca-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
