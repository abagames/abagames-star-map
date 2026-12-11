---
title: "JEX — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/moonrit"]
status: draft
updated: 2026-11-05
---

# JEX — メカニクス記録

保存commitのbundle内game moduleの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。16×16のLED matrixで、流れる地面の上を左右に動いて跳ぶ。下を押すと自爆して跳ね上がり、爆発に巻き込んだmeteorが誘爆して連鎖するほど点が上がる。ただし爆発は足元の地面も消す。meteorが地面へ落ちても地面が削れる。下へ落ちると終了。自爆は着地ごとに1回。 保存commitのbuild済みbundle（minify済み）のうち、game module "ZCfc" と共通module "Cmo+"（scene/score）を読解した。変数名は短縮名。LED matrixの色indexと描画優先度を含む共通module内部・配信物同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [web-015bc0ae-standard.json](web-015bc0ae-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
