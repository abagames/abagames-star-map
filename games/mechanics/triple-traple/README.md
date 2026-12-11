---
title: "TRIPLE TRAPLE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/html5/tt/main.js"]
status: draft
updated: 2026-11-05
---

# TRIPLE TRAPLE — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。分類/依存処理補完と全15 slot第二読・実行は未完了。

2026-11-05：時間の依存のduration行を、記録済みの説明のとおり処理順（sequence）または周期（frequency）へ移した。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-b709d83b-standard.json](web-b709d83b-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：色をconfiguration、特殊cubeの周期をtime、cube数上限の失敗をobjective_failureに分類。同時接触の処理（isRemoving guard）を記録。 |
