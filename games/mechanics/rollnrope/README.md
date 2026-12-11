---
title: "ROLLNROPE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# ROLLNROPE — メカニクス記録

Tapで走って中央へ入り、保持でjumpする。ropeが特定の角crossを通る時にjump modeなら回数を減らし、高さに応じて加点する。必要回数を終えると次のropeへ進むが、同frameの旧rope hitboxへの接触も終了判定に残る。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：難度で1 updateあたりの移動量が増える行のtargetを、位置から移動量を表すspeedの算出状態へ付け替えた（原資料で確認）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-7aec2ab0-standard.json](web-7aec2ab0-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
