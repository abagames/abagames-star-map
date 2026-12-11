---
title: "DARK SORT — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
updated: 2026-11-05
---

# DARK SORT — メカニクス記録

自動往復するgateを保持でlight、非保持でdarkにし、同じ明暗の落下orbを回収する。一致回収でcomboを先に増やして加点、不一致接触で終了し、取り逃しはcombo0で継続する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-f51c267e-standard.json](web-f51c267e-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |

視界半径55に対し接触領域はdy23..28/abs(dx)<14なので全て視界内。判定branchが視界条件を参照しないことは、視界外接触が実際に成立することを意味しない。採用engineはrevised entryの@latestを2026-10-09に解決/保存した1.5.0 bytes。公開当時latest/実プレイは未確認。
