---
title: "CHARGE RUSH — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/html5/cr/main.js"]
status: draft
updated: 2026-11-05
---

# CHARGE RUSH — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。分類/依存処理補完と全15 slot第二読・実行は未完了。

2026-11-05：時間の依存のduration行を、記録済みの説明のとおり処理順（sequence）または周期（frequency）へ移した。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c93087eb-standard.json](web-c93087eb-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：弾の向きをorientation、境界をbounded、群が空になる進行をobjective_completionに分類。同priorityの同時処理（1発で複数Enemy、Ship二重終了、Shot×Bulletの継続加点）を記録。 |
