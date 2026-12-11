---
title: "PAINT BALL — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-11-05
---

# PAINT BALL — メカニクス記録

往復照準のタイミングで黄色い球を投げ、盤面を塗って流入する青い球を遅らせる。青い塗りの上書きと球への接触で倍率が増え、端への帰還と投擲で戻る。待機球の表示も青い球との接触判定に使われる。青い球の下端退出で終了する。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-431f9e95-standard.json](web-431f9e95-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
