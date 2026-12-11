---
title: "GOLFME — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# GOLFME — メカニクス記録

保持で角度を変え、解放で固定速さのjumpを行う。得点はscroll量。ground状態には床支持による落下開始がなく、jump中の着地は移動前の接触queryを使う。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-98cf2aef-standard.json](web-98cf2aef-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
