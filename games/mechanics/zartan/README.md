---
title: "ZARTAN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# ZARTAN — メカニクス記録

押下で候補支点を保存し、保持でその支点方向へ加速する。候補は右側から垂直距離で選び、候補なしでも旧参照を保持する。scroll量を得点とし、下端退出で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-84d697c6-standard.json](web-84d697c6-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
