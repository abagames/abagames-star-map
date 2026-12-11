---
title: "SMILY ANGRY — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# SMILY ANGRY — メカニクス記録

固定mainのhash版と同commit entry/linked1.0.2 engineから主要ルールの共通15項目を第一読・型付き接続・第二読で確認した。語彙0.2を使用。詳細量・乱数分布・稀な例外は後段。ゲーム全体の網羅やdoneを主張しない。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-eb4e36f5-standard.json](web-eb4e36f5-standard.json) | draft | 17セクションの主要ルールと根拠。共通15項目確認済み。 |
