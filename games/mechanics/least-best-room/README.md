---
title: "Least Best Room — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/flash/lbr/index.htm"]
status: draft
updated: 2026-11-05
---

# Least Best Room — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。cordでつながった体に力をかけて、上へ流れ続ける部屋を登る。落ちてくる球は撃つと膨らんで破裂し、小さなenergyをまく。energyは常に減り、尽きるかmineに触れると自機を失う。得点は到達した最高の高さ。撃つと反動で体が押される。 公式page配布のsource zip（lbr0_2.zip）のActionScriptを読解した。物理engine（APE）の内部と衝突応答、Body/Cord/Floorの拘束の詳細、Title/Store、描画/音、配信SWFとの同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [flash-0-2-75fa6593-standard.json](flash-0-2-75fa6593-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
