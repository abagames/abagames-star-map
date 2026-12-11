---
title: "INVORB — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/one-button-for-all"]
status: draft
updated: 2026-10-11
---

# INVORB — メカニクス記録

Tapで周回する自機から接線shotを撃ち、保持で周回を速める。shotと敵は共通の重力moduleで曲がり、敵を中心から遠くで破壊するほど得点が高い。敵が全て消えると最大16体までwave数を増やし、自機と敵の接触で終了する。

固定main/TS/local ob helpersの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e7d95b7e-standard.json](web-e7d95b7e-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
