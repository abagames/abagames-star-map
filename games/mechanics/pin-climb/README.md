---
title: "PIN CLIMB — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-11-05
---

# PIN CLIMB — メカニクス記録

固定main主要15項目を型付き接続。同commit entry/linked1.1.1照合と必要15項目の第二読済み。詳細量/全生成/稀な例外は後段。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-0c5f7e63-standard.json](web-0c5f7e63-standard.json) | draft | 伸縮/回転、anchor参照交換と距離報酬、scroll/下退出失敗。 |
