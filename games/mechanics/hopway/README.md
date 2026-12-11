---
title: "Hopway — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/vibe-game-coding-testbed"]
status: draft
updated: 2026-10-12
---

# Hopway — メカニクス記録

保存commit f71794977cd6cd4afb203c9528c0084452dd0ca5の通常browser主要ルールを型付き接続。4方向hop/oil強制slide、car・static接触とtime-score0の遅延death、上端到達の残時間×zone倍率加点、lane別car生成/追従/lane変更、event起動上限と難度を区別。採用主要全15項目原資料第二読/必要項目確認済み。clock二増による各call数、zone二度再生成、extend条件、描画cell分岐の設定箇所不在を照合。全event内部/稀同call/engine内部/配信版一致/実行/戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-7914fb48-standard.json](web-7914fb48-standard.json) | draft | 通常browser主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
