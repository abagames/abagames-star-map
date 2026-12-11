---
title: "SCREEN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# SCREEN — メカニクス記録

自動旋回する照準で3発撃つと、弾切れ中は毎frame移動目標を左右反転し、中央を跨いだ時に補充してその目標へ進む。自機の反対半面は隠れるが中央線は弾を遮らない。敵は青rect接触で撃破・倍率加点し、未撃破の下端退出で終了する。撃破判定と、その後の弾消費を分けた。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-46daab79-standard.json](web-46daab79-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
