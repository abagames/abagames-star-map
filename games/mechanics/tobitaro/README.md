---
title: "TOBITARO — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/tobitaro"]
status: draft
updated: 2026-10-11
---

# TOBITARO — メカニクス記録

pressで自動横歩行を反転し、接地releaseでjumpする。連続item回収で加点量を増やし、score閾値で次の横hazardからlife itemを出す。被弾は予備lifeを消費し、予備なしなら落下後終了。初回releaseは消費する。

固定bundleのゲームmoduleと採用util helpersの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-0150ee4a-standard.json](web-0150ee4a-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
