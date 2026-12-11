---
title: "Blaze Thrust — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
updated: 2026-11-05
---

# Blaze Thrust — メカニクス記録

固定main主要15項目を型付き接続。同commit entry/linked1.4.0照合と必要15項目の第二読済み。詳細量/全生成/稀な例外は後段。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-61eee7a7-standard.json](web-61eee7a7-standard.json) | draft | size生存/風force共用、oxygen消費回復と倍率得点。 |
