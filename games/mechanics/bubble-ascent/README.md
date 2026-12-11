---
title: "Bubble Ascent — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/chat-craft-click"]
status: draft
updated: 2026-10-11
---

# Bubble Ascent — メカニクス記録

Tapで上向き速度を加え、自動横泳ぎする魚を下退出から守る。泡回収で横泳ぎを速め岩を破壊できる状態になり、岩の連続破壊で加点する。通常岩接触はknockback、通常壁接触はpowerと連続破壊counterを消す。

固定main/固有entry/local helperの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-0ba8b2eb-standard.json](web-0ba8b2eb-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
