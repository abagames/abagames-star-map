---
title: "THUNDER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/blob/5f2086b6d8bab3a544d5b4e244c29da451e0389c/docs/thunder/main.js", "https://github.com/abagames/crisp-game-lib/tree/4042498623a174c30dc553acfcb11487eb888f51"]
status: draft
updated: 2026-10-23
---

# THUNDER — メカニクス記録

[第1段階調査記録](../../mechanics-stage1.md)と[共通チェック記録](../stage1-checks.json)に範囲・不足・根拠を保存する。コードの主要ルールを確認した記録であり、実プレイと全体戦略は未調査。別版や1x111収録版のルールを混ぜない。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [thunder-web-5f2086b-standard.json](thunder-web-5f2086b-standard.json) | draft | 固定コミットの主要入力・効果・相互作用・資源・得点・進行・終了と根拠。 2026-10-20著者判断の語彙0.3でprevLineを語彙0.3の関係linked_toに分類し、必要項目確認（語彙0.3へ移行）。 2026-10-23（著者指示、Atlas試行2）：入力と自動の両方で発動していた`turn`を、入力の`turn`（automatic=false）と端での自動反転の`turn-at-edge`（automatic=true）へ分割した。 |
