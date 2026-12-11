---
title: "KNIGHT VS. PAWNS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-11-05
---

# KNIGHT VS. PAWNS — メカニクス記録

固定main主要15項目を型付き接続。同commit entry/linked1.4.0照合と必要15項目の第二読済み。詳細量/全生成/稀な例外は後段。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-9cd90631-standard.json](web-9cd90631-standard.json) | draft | 候補情報の巡回/press移動・位置報酬、pawn前進/生成と同位置失敗。 |
