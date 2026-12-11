---
title: "LLAND — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-08
---

# LLAND — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。同commit entry/linked1.0.2 engineのcacheを照合し全15項目第二読済み。13確認・2不足。主要分類/重要typed効果と限定実frame結果不足を保持。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-696fa1b2-standard.json](web-696fa1b2-standard.json) | draft | 17セクションの主要ルール部分記録。 |

全15項目第二読（2026-10-08）。着地した同mountain個体のtarget→hazard役変化とterrain_change保持を接続。landed early returnはphysics/terrainだけ停止しengine ticks/difficultyは進む。状態分類とpre-move collision/同時処理のtyped補完不足を残す。
