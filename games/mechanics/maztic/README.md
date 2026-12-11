---
title: "MAZTIC — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/petit-game-lib"]
status: draft
updated: 2026-10-24
---

# MAZTIC — メカニクス記録

固定commitの主要TypeScriptと共通6依存を照合し、通常操作版の全15項目を第二読した。12項目確認・3項目不足。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c50f115d-standard.json](web-c50f115d-standard.json) | draft | 通常操作版の全15項目第二読、12確認・3不足。 2026-10-20補完で必要項目確認：beforeHitの戻りと再判定・ballどうしの逐次判定を確認し、向きorientation・盤面configuration・level・画面状態mode（語彙0.2）、level依存抽選の難度increaseに分類。 |

keyboard/pointerのpressは一斉tile切替に合成するが、hold retryはpointerだけを参照する。ballは格子上を自動移動し、time0で全ballのgoal位置を判定する。tile切替/soft wall除去は同level内で保持しretryで復元する。生成器の候補評価は得点や可解性保証へ読み替えない。方向/盤面/level分類、difficulty target、wall beforeHitの重要効果補完が残る。

## URL aの自動回答mode（variantとしない）

query key aがあると、最初のlevelで、生成器がlevelを作るときに記録した操作列（解答）を自動で再生する。再生中はプレイヤーのpressが効かず、次のlevelで通常操作に戻る。プレイヤーが遊ぶ規則ではなく解答の表示なので、variantとしない。2026-10-08に別variant（`web-c50f115d-answer`）として記録したが、著者の指摘を受けて2026-10-24に取り除いた。他作品のdemo AI・debug・テスト用の設定をvariantに含めない扱いと揃えた。
