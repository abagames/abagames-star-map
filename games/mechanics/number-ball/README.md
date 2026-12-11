---
title: "NUMBER BALL — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-22
---

# NUMBER BALL — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。同commit entry/linked1.0.2 engine cacheを照合し全15項目第二読済み。11確認・4不足。主要分類/重要typed効果と限定実frame結果不足を保持。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-fff931cf-standard.json](web-fff931cf-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：数字をconfiguration、段階をmodeに分類し、shootをplayerの行動とした。段階は相互作用の条件で役の変化は無いとした。照合の順、removeの通し番号による詰めの遅れ、押し合いの二重適用を記録。 |

全15項目第二読（2026-10-08）。ball非消費/floor消費→score・倍率を接続。倍率double/halfとscrollboost、floor判定がball更新に先行する順序を補完。manual/auto射出、ball phase役と状態分類、packing/impulse効果接続を残す。
