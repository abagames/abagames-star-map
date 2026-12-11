---
title: "XRD — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/moonrit"]
status: draft
updated: 2026-10-13
---

# XRD — メカニクス記録

保存commitのbundle内game moduleの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。16×16のLED matrixで道路と川を渡る。車と水に触れると死に、丸太は乗ると横へ運ばれる。下からは赤い帯が追い上げてくる。上のgoalへ着くと青い波が上がって帯を押し戻し、波が上がる行ごとに点が入る。同じ盤面で3回着くと次の盤面。残機2。 保存commitのbuild済みbundle（minify済み）のうち、game module "ZCfc" と共通module "Cmo+"（scene/score）を読解した。変数名は短縮名。LED matrixの色indexと描画優先度を含む共通module内部・配信物同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-82ce2adf-standard.json](web-82ce2adf-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
