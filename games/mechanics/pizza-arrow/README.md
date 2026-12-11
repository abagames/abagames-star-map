---
title: "PIZZA ARROW — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-23
---

# PIZZA ARROW — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。全15項目を第二読。12確認・3不足。分類/重要typed効果と限定実frame結果は残る。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e1380cc3-standard.json](web-e1380cc3-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：回転角をorientation、残りの範囲をbody_size、速さの倍率をspeedに分類し、pizzaの角度を消費して得点にする変換を加えた。yellow優先の判定と矢の在庫を記録。 2026-10-23（著者指示、Atlas試行2）：入力と自動の両方で発動していた`release`を、入力の`release`（automatic=false）と上限到達での自動射出の`release-at-limit`（automatic=true）へ分割した。 |
