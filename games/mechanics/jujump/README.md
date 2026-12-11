---
title: "JUJUMP — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# JUJUMP — メカニクス記録

Tapのたびに横方向を反転してjumpし、空中連打ではjump力が減衰する。床への接触は位置を上へ補正し、速度とjump力を回復する。保持は重力を弱め、scroll量が得点になる。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-fb277a1d-standard.json](web-fb277a1d-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
