---
title: "SKI ZONE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/petit-game-lib"]
status: draft
updated: 2026-11-05
---

# SKI ZONE — メカニクス記録

保存commitのbundle内game moduleの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。下から上へ流れてくるgate（I-----I）の横線の上に乗り続けると、乗っている間ずっと点が入り、1 frameあたりの点も増えていく。線から外れると点は半分ずつ下がる。両端の柱に触れると終了。scoreが増えるほど速くなる。 保存commitのbuild済みbundle（minify済み）のうち、game module "ZCfc" を読解した。変数名は短縮名。petit-game-libの入力/terminal/描画/音の共通module内部・配信物同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [web-0a3c17eb-standard.json](web-0a3c17eb-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
