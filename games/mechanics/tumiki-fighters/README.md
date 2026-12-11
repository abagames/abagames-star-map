---
title: "TUMIKI Fighters — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
updated: 2026-11-05
---

# TUMIKI Fighters — メカニクス記録

[記録規則](../README.md)に従うvariant別JSON。[試行結果・要約](../../../docs/history/mechanics-pilot.md)で比較と調査限界を確認できる。各JSONのcoverageとsurvey_scopeを併読する。

2026-10-20に採用主要15slotを原資料第二読し、必要項目を確認した。既存記録に誤りは見つからず、落下中の破片が敵弾を消すこと（破片は残る）、slow保持の引き込み中は付着物が撃たず敵弾も受けない（同じinstanceの武器・遮蔽の役が外れて戻る）、slow保持で射撃方向が固定されること、GAME OVER後のcontinue（credit 2、score 0・left 2で同じstageを最初から）を追記した。根拠はJSONのc-second-core-20261020とr2-*。全敵・全弾幕・stage出現表、実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [windows-0-21-extra.json](windows-0-21-extra.json) | draft | 対象版・mode、17項目、claimと根拠、調査範囲を保持。2026-10-20全15slot第二読/必要項目確認。 |
