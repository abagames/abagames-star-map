---
title: "RPS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-11
---

# RPS — メカニクス記録

押すたびに右のレーンへ移り、手の種類も循環する。自動上昇する目標位置と同レーンの敵を照合し、勝ちは得点と翌frame除去、あいこは押戻し、負けは倍率resetと一時操作禁止になる。敵の下端退出が終了原因。表示位置と対戦用目標位置を分けた。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-8170cb77-standard.json](web-8170cb77-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
