---
title: "UNCTRL — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# UNCTRL — メカニクス記録

Tapで単一弾を発射し、保持で上へ、離すと下へ加速する。敵弾消去で倍率を倍増し、tank撃破では10倍点を得て次弾と倍率をresetする。固定自機の危険判定は最後のred rect接触で、消去済み弾の当frame hitboxも残る。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-071f99f5-standard.json](web-071f99f5-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
