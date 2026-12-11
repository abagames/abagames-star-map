---
title: "IN TOW — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-22
---

# IN TOW — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。linked engineの主要入力/描画/得点/終了を照合し全15項目第二読済み。12確認・3不足。主要分類/効果/画像等の不足を保持。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-7916ebae-standard.json](web-7916ebae-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：chickの追従を語彙0.3のfollows、過去位置の列をsequence（position）、空中/着地をmodeに分類。列の後ろ側の落下と床の端での支えの消失を相互作用へ補った。 |

固定commitのentry HTMLとリンクengine bundleを保存し、difficulty=ticks/3600+1、描画順collision、remove/end/addScoreを照合した。endは呼出元を中断しない。入力adapter/全15項目第二読と主要分類、画像範囲/実frame結果の確認は残る。

全15項目第二読（2026-10-08）。空中jumpのchick消費→上向き速度と回収後count得点を接続。追随history関係のカテゴリ、主要状態カテゴリ、suffix損失等のtyped効果補完が残る。
