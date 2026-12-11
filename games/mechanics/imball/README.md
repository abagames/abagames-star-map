---
title: "IMBALL — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/one-button-for-all"]
status: draft
updated: 2026-11-05
---

# IMBALL — メカニクス記録

Tapでballの横速度を反転し、押し状態への切替で速さ4倍、解放で1/4にする。racketは自動往復し、ball反射で倍率を1へ戻す。Block破壊は旧倍率で加点して倍率を増やし、ball下退出又はracketへのwall接触で終了する。

固定main/TS/local ob helpersの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-5a1c4acd-standard.json](web-5a1c4acd-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
