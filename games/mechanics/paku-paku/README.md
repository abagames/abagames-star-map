---
title: "PAKU PAKU — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
updated: 2026-10-20
---

# PAKU PAKU — メカニクス記録

[記録規則](../README.md)に従うvariant別JSON。[試行結果・要約](../../../docs/history/mechanics-pilot.md)で比較と調査限界を確認できる。各JSONのcoverageとsurvey_scopeを併読する。

2026-10-20に採用主要15slotを原資料第二読し、必要項目を確認した。main.jsの規則に誤りは見つからず、未調査だったcrisp-game-lib 1.1.1側の入力合成（keyboardとpointerの押下）、score初期化（0）、difficulty式（ticks/3600+1、自機・ghostの速さとpower時間に掛かる）を埋めた。根拠はJSONのc-second-core-20261020とr2-*。keyboard/pointerの個々の対応、乱数分布、実行・戦略は未確認。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-5f2086b-standard.json](web-5f2086b-standard.json) | draft | 対象版・mode、17項目、claimと根拠、調査範囲を保持。2026-10-20全15slot第二読/必要項目確認。 |
