---
title: "piyopoyon — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/jsgame256", "https://github.com/abagames/jsgame256/blob/f75cdd083296d06810a994a3954648a55cae6d47/docs/piyopoyon.html"]
status: draft
updated: 2026-11-05
---

# piyopoyon — メカニクス記録

固定commitのTSと個別配信用HTMLを読んだ。[調査ノート](../stage1-survey-notes.json)の主要ルールを型付き効果・状態・得点イベントへ接続した。全15必要slotを原資料と第二読し、境界・timing・resetの終了scope等の不足を記録した。第二読の実施と必要項目の確認済みは区別し、Atlas profileは未成立。実プレイ・pixel rendererの実行は未調査。

## 衝突時のやり直しについて（著者の言明）

> やり直しはゲームの特徴ではなく、256文字以内で実装するための制約でやむなくなっている
>
> — 著者による直接の言明, 2026-10-23（jsgame256の作品について。Atlas試行3の確認中）

記録は、衝突時に得点とフレームカウンター`T`を戻す処理を、実装どおりに保持している。この処理は、設計上の遊びではなく、文字数の制約による実装上の結果である。比較や分析でこの処理を作品の特徴として扱うかは、上の言明を踏まえて判断する。Atlasでは、この処理から作られるtokenを比較から外した（著者判断、2026-10-23。[Atlas試行3の報告](../../../docs/history/atlas-plan-and-trials.md#試行3判断の反映2026-10-23)）。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [piyopoyon-web-f75cdd0-standard.json](piyopoyon-web-f75cdd0-standard.json) | draft | 17セクションの部分記録。入力・主要行動・相互作用・得点/resetと根拠、分類保留・未接続項目。 2026-10-20補完で必要項目確認：境界（bounded/wrap）、timing依存なし、障害物の速さ増加をincrease、T=0のresetをrun継続の罰に分類。 |
