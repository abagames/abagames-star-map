---
title: "Labyracer — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/vibe-game-coding-testbed"]
status: draft
updated: 2026-11-05
---

# Labyracer — メカニクス記録

保存commit f71794977cd6cd4afb203c9528c0084452dd0ca5の通常browser主要ルールを型付き接続。煙残留stun/特殊旗/半maze再生成とsweep/燃料/残機/難度を区別。採用主要全15項目原資料第二読/必要項目確認済み。煙残留消費/同id値copy/初期化持越し差/maze型表現を補修。全seed/稀同update/engine内部/配信版一致/実行/戦略は未確認。

2026-11-05：敵が危険でなくなる行を、気絶・凍結（遊びの仕組み）と出現後120 tickの猶予に分けた（原資料で確認）。著者の判断で、出現の猶予はAtlasの比較から外す。

| Path | Status | Summary |
| --- | --- | --- |
| [web-25a5538b-standard.json](web-25a5538b-standard.json) | draft | 通常browser主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
