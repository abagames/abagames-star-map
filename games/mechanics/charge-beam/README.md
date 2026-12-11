---
title: "CHARGE BEAM — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-11-05
---

# CHARGE BEAM — メカニクス記録

固定main主要15項目を型付き接続。同commit entry/linked1.1.1照合と必要15項目の第二読済み。詳細量/全生成/稀な例外は後段。

2026-11-05：`obj-overlap`のactor・targetは1つのentityに定められないためnullのまま理由を記した（根拠c37）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-ba82e694-standard.json](web-ba82e694-standard.json) | draft | charge/発射、容量消費/敵縮小、coin別生成/回収と負得点penalty。 |
