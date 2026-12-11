---
title: "HAKOSAN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/hakosan"]
status: draft
updated: 2026-10-22
---

# HAKOSAN — メカニクス記録

固定commitの主要TypeScriptを型付き部分記録へ接続した。generator/random/utilを接続し滑走/UNDO関数を限定実行した。全15項目第二読・入力adapter/生成器全体の実結果は未完了。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-99f023af-standard.json](web-99f023af-standard.json) | draft | 主要入力・行動・相互作用・得点・進行・終了の部分記録。 2026-10-22補完で必要項目確認：同commitのvendor bundleを追加取得してUNDO/RESET buttonの入力（押して離す）を接続。stage番号をlevel、箱の向きをorientationに分類し、到達後のbutton操作の結果を記録。generatorのfallbackが無効なときの挙動は未実行。 |

[滑走/UNDO限定実行](../../../sources/hakosan-undo-probe.json)には結果と再実行scriptを保存した。

全15項目第二読済み、11確認・4不足。入力UI・state/space分類と生成器/完了後操作の実結果は未確認。

2026-10-22：保存原資料の再読で不足だった項目を補完し、全15項目が必要項目確認になった（内容は表の要約と記録JSONのr3-*根拠）。上の段落にある不足の記述はそれ以前の状態である。
