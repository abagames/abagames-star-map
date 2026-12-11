---
title: "UNDERTOW — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
updated: 2026-11-05
---

# UNDERTOW — メカニクス記録

潜水艦でsurvivorを拾い、帰港又はferryへ渡して救出する。敵collectorを沈めると積載を新たな水中個体として取り戻せる。8wave campaign。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読。14項目確認、同esub接触機能の役分類は保留。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-26f87d93-standard.json](web-26f87d93-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 2026-10-20著者判断の語彙0.3でesubのstalking中だけ船体接触がobstacleからhazardへ変わる役の変化を記録し、必要項目確認。 |
