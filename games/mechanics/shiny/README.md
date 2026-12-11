---
title: "SHINY — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-10-11
---

# SHINY — メカニクス記録

保持で雨を降らせ、歩行者を各自の時計に従って走らせる。強い雨は歩行者に吸収されなければ足場を削り、回復途中の足場は支持しない。右端退出は残る足場量と配列人数で加点し、最後の落下損失で終了。群補充とstock、実在人数を区別した。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-765f080a-standard.json](web-765f080a-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
