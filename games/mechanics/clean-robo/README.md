---
title: "CLEAN ROBO — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-10-11
---

# CLEAN ROBO — メカニクス記録

保持で三角形の旋回を止め加速し、辺で黄色いごみを回収する。回収後の壁接触は距離を縮め、未回収なら速度を戻し壁を広げる。壁の中央頂点が画面外へ出ると終了。倍率は回収後に増え、非保持中に減る。赤い取り逃し表示は主要接触対象ではない。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-1a33a0dc-standard.json](web-1a33a0dc-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
