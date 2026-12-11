---
title: "BOOMERANG DEFENSE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/html5/bd/main.js"]
status: draft
updated: 2026-10-22
---

# BOOMERANG DEFENSE — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。分類/依存処理補完と全15 slot第二読・実行は未完了。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-a50ea81a-standard.json](web-a50ea81a-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：仮軌道の種類・曲がり具合をconfiguration、往復段階をmode、境界をboundedに分類。投点=開始位置で仮軌道のwhileが終わらないことをコードから確定（実操作での到達は未確認）。生成順の同時処理を記録。 |
