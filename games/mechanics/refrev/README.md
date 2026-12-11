---
title: "REFREV — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/one-button-for-all"]
status: draft
updated: 2026-10-11
---

# REFREV — メカニクス記録

Tapで現weaponを撃ち、保持で横往復を速める。敵弾にshotを当てると別Bonusを生成して回収で得点倍率を増やし、敵破壊では基礎1に倍率を掛ける。weapon itemはtypeを切り替えlevelを増やす。敵又は敵弾への自機接触で終了する。

固定main/TS/local ob helpersの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-b4cbff64-standard.json](web-b4cbff64-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
