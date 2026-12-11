---
title: "PILEUP（agentic-gamedev-games）— メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
updated: 2026-11-05
---

# PILEUP（agentic-gamedev-games）— メカニクス記録

2026-11-05にカタログへ追加した、agentic-gamedev-gamesの迷路の逃走劇PILEUP（2026）。固定commit `f30b52a`のcore.js全体と、main.jsの入力からstepへの接続を対象にした。主要ルールを語彙0.3へ接続し、必要15項目を原資料との第二読で確認済み。2020年のcrisp-game-lib版[PILEUP](../pileup/README.md)（game_id `pileup`）とは題名が同じだけの別作品なので、game_idを`pileup-getaway`に分けた。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-244cf91e-standard.json](web-244cf91e-standard.json) | draft | 自機が残すtyre tracksをパトカーが順にたどり（語彙0.3のfollows、trailはsequence）、交差・折り返しで正面・横から出会った車がwreckになり後続を引き込む。wreckのn台目は100×n×zone倍率、quotaで出口が開き、7×7のdistrictを出口の選択で進んで市外へ出ると勝ち。life/run/districtの終了と根拠。 |

各districtの迷路の形、乱数分布、稀な同tickの重なり、実行・実プレイ・戦略は後段。

## 前例への分類の統一（2026-11-05）

PARALLAXIAの分類の見直しと同時に照合し、パトカー・dog unit・heavy vanの役を、PAKU PAKU・Labyracer・HEAD RUSHの追跡役と同じ`enemy`と`hazard`に直した（どれも接触で自機を捕まえる）。Atlasの最近傍は変わらず、近い作品はない（最も近いBurger Stackで0.666）。自機の通った跡を追う中心のルールに対応する作品がないためである。
