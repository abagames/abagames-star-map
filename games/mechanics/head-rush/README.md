---
title: "HEAD RUSH — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
updated: 2026-10-20
---

# HEAD RUSH — メカニクス記録

自動巡回する自機をgapで内外laneへ移し、boostで速さを上げる。powerで逆走convoyを食べ、truckから得る基礎倍率と連続eat/途中lane変更で報酬を増やす。片halfのdot全消去後に反対側flagを回収して元halfを更新し、speed tierを上げる。life又は180秒の枯渇で終了。

固定HR core全体/main入力/entryの主要ルールを接続。共通15項目を第二読し14項目確認、過去軌跡追従のrelation分類1項目保留。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e29ee20e-standard.json](web-e29ee20e-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 2026-10-20著者判断の語彙0.3で過去軌跡の追従を語彙0.3の関係followsに分類し、必要項目確認。 |
