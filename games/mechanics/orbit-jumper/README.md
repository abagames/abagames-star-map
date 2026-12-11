---
title: "Orbit Jumper — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/chat-craft-click"]
status: draft
updated: 2026-10-11
---

# Orbit Jumper — メカニクス記録

Tapで惑星軌道から接線方向へ発射し、別の惑星へ接触するとその軌道へ入る。発射は燃料20を消費し、中央軌道では燃料を減らし、他の軌道では回復する。非中央着地の連続回数で倍率を増やし、燃料切れ・飛行退出・搭乗惑星退出で終了する。

固定main/固有entry/local helperの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-7561adde-standard.json](web-7561adde-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
