---
title: "CIRCLE W — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# CIRCLE W — メカニクス記録

保持で操作円を広げ、通常円への接触で操作対象を同じ円のまま乗り換える。接触半径に応じ倍率を増し、更新後倍率で加点する。小半径は毎frame倍率を減らす。危険円への接触で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c483e446-standard.json](web-c483e446-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
