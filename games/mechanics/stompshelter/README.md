---
title: "STOMPSHELTER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
updated: 2026-11-05
---

# STOMPSHELTER — メカニクス記録

Tapで二段jump、Holdで横driftを増やして上昇する。足場は着地や落下物で損傷し、敵stompでbounceとcombo点を得る。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：次の敵までの距離の難度変化のdirectionを、原資料に合わせてdecreaseへ直した。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-43d762a3-standard.json](web-43d762a3-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
