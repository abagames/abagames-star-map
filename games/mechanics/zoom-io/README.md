---
title: "ZOOM IO — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-11
---

# ZOOM IO — メカニクス記録

保持でzoomし向きを固定して前進する。放すとzoomを戻しながら旋回する。中心のcyanへ黄色arrowが接触すると倍率ceil分を得て消え、赤arrowなら終了する。非playerの接触判定には距離と画面内の描画gateがある。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-12a14544-standard.json](web-12a14544-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
