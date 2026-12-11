---
title: "TWO LANE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-11
---

# TWO LANE — メカニクス記録

Tapで左右laneを切り替え、保持で加速する。coinは速度の二乗に基づく点へ倍率を掛け、回収後に倍率を増す。脱線は即終了せず倍率resetと減速を起こし、速度が閾値を下回ると終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-d3386e01-standard.json](web-d3386e01-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
