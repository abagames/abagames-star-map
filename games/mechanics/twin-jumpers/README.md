---
title: "TWIN JUMPERS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
updated: 2026-11-05
---

# TWIN JUMPERS — メカニクス記録

固定main主要15項目を型付き接続。同commit entry/linked1.4.0照合と必要15項目の第二読済み。詳細量/全生成/稀な例外は後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-2e53164c-standard.json](web-2e53164c-standard.json) | draft | 2体同時操作/共有powerと着地猶予/scroll得点。 |
