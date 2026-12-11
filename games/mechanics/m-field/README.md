---
title: "M FIELD — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# M FIELD — メカニクス記録

二段跳躍で地雷を踏んで遅延爆発を起こし、敵を巻き込んで倍率を倍増させる。保持は前進加速と重力減少に作用する。敵への下降接触は反跳するだけで、敵を消さない。爆発は自機にも危険。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-03814623-standard.json](web-03814623-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
