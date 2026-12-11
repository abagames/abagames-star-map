---
title: "TAPPUMP — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# TAPPUMP — メカニクス記録

Tapで上向き速度を加え、保持で円を膨らませながら上昇する。coinの得点は円の半径、針接触または半径に応じた上下退出で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-6cedc650-standard.json](web-6cedc650-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
