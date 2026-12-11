---
title: "COMET SLASH — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.github.io/crisp-game-lib-12-games/comet-slash/"]
status: draft
updated: 2026-10-13
---

# COMET SLASH — メカニクス記録

保存commitのmain.jsの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。彗星の頭は当たると死ぬが、尾は無害で切ると点になる。頭に近い所を切るほど多く切れて高得点。頭をかすめた直後に切ると追加点、1振りで複数の彗星を切ると倍になる。彗星は切らなくても去ればwaveが進む。16 waveで終わり。 保存commit 8c71950のdocs/comet-slash/main.jsを読解した。演出（hit stop/花火/popup/音）、attractの自動操作、name entryと順位表、crisp-game-lib内部、編隊の配置（makeWarn/queueFormation）の詳細、配信pageとの同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-82fc0610-standard.json](web-82fc0610-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
