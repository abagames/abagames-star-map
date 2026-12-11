---
title: "OVERTURN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
updated: 2026-11-05
---

# OVERTURN — メカニクス記録

左右保持でtableを回し、画面下向き重力下のballを摩耗するrimとdrop targetsへ誘導する。bank完成で点灯数に応じてrimを修復し倍率を増やすが、進行により永久voidも増える。hubのlock/多球・循環roundを経て、stock枯渇で終了する。

固定core全体/main入力接続の主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：actor・targetがともにnullだった相互作用のtarget（効果の唯一の対象）、または入力の行のactor・理由を記入した。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c0a36c5f-standard.json](web-c0a36c5f-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
