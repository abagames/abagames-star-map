---
title: "sort-war — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/sort-war"]
status: draft
updated: 2026-10-22
---

# sort-war — メカニクス記録

固定commitの主要TypeScriptを型付き部分記録へ接続した。共通依存照合と全15項目第二読は未完了。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-29b78fc5-standard.json](web-29b78fc5-standard.json) | draft | 主要入力・行動・相互作用・得点・進行・終了の部分記録。 2026-10-22補完で必要項目確認：共有の並びを語彙0.3のsequence、program文字列をconfiguration（文字列の型は語彙に無くnull）、実行中をmode、間隔と連続errorをtimeに分類。停止を3件（両側の完成と両error継続）に分け、同じ回の両側swapと整数でない添字の扱いを記録。 |

code/screen/utilとinterpreter公開step/native bindingを照合済み。全15項目第二読と実結果確認は未完了。

全15項目第二読済み、10確認・5不足。入力/状態/空間/停止分類と同時swap/browser実結果は不足を保持する。

2026-10-22：保存原資料の再読で不足だった項目を補完し、全15項目が必要項目確認になった（内容は表の要約と記録JSONのr3-*根拠）。上の段落にある不足の記述はそれ以前の状態である。
