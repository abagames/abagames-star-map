---
title: "FORFOUR — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# FORFOUR — メカニクス記録

盤面を90度回し、4方向から飛来する色を空セルへ定着させる。同色の連結maskが4以上になると消去し、中央coreから切り離れた色も追加消去して加点する。定着用空セルを盤面内に見つけられないと終了。飛来個体と整数gridへの色配置を区別した。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-644db62e-standard.json](web-644db62e-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
