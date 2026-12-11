---
title: "Zig-Zag Pressure — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
updated: 2026-11-05
---

# Zig-Zag Pressure — メカニクス記録

Tapで縦方向を反転し、壁に跳ね返って倍率得点を得る。壁の本体接触や横退出で予備lifeを失い、無敵中の旧位置bodyは壁を消す。得点閾値でlifeが補充される。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-b3bcae78-standard.json](web-b3bcae78-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |

採用engineは保存SHA256 dcd691df35c1b1ad7fdef449aa8f9b6bd8fc189ba39db782138df034d4ebcb63。同commit entryからlocal docs/bundle.jsへ接続する。 実プレイは未実施。
