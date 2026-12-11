---
title: "springcar — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/jsgame256", "https://github.com/abagames/jsgame256/blob/f75cdd083296d06810a994a3954648a55cae6d47/docs/springcar.html"]
status: draft
updated: 2026-10-20
---

# springcar — メカニクス記録

固定commitのTSと個別配信用HTMLを読んだ。[調査ノート](../stage1-survey-notes.json)の主要ルールを型付き効果・状態・得点イベントへ接続した。全15必要slotを原資料と第二読し、境界・timing・resetの終了scope等の不足を記録した。第二読の実施と必要項目の確認済みは区別し、Atlas profileは未成立。実プレイ・pixel rendererの実行は未調査。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [springcar-web-f75cdd0-standard.json](springcar-web-f75cdd0-standard.json) | draft | 17セクションの部分記録。入力・主要行動・相互作用・得点/resetと根拠、分類保留・未接続項目。 2026-10-20補完で必要項目確認：境界（bounded/unbounded/wrap）、押す長さと跳ぶ窓のtiming、T=0のresetをrun継続の罰（boxpress/sinebombと同じ扱い）に分類。 |
