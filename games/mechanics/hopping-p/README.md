---
title: "HOPPING P — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-11
---

# HOPPING P — メカニクス記録

自動跳躍する文字の横向きを押下で反転する。P回収は全nonplayerの方向を反転し、一定期間enemyを得点対象へ変える。期間中の自機は大きくなり空中更新を2回行い、連続回収で倍率が倍増する。期限後は通常の接触失敗へ戻る。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-6249ca40-standard.json](web-6249ca40-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
