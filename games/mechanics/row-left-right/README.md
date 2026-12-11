---
title: "ROW LEFT RIGHT — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/html5/rlr/main.js"]
status: draft
updated: 2026-11-05
---

# ROW LEFT RIGHT — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。分類/依存処理補完と全15 slot第二読・実行は未完了。

2026-11-05：時間の依存のduration行を、記録済みの説明のとおり処理順（sequence）または周期（frequency）へ移した。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-55a951b6-standard.json](web-55a951b6-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：oar角と船の向きをorientation、境界をwrap/boundedに分類し、漕ぎの向き効果を行動へ接続。同時処理（Bonusは1回だけ、被弾より先）を記録。 |
