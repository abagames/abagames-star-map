---
title: "LAVA SURFING — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/chat-craft-click"]
status: draft
updated: 2026-10-11
---

# LAVA SURFING — メカニクス記録

Tapで支持帯からjumpし、保持で帯を通過して下降する。自機は縦にwrapし、帯へ追従する鉱石を回収すると倍率を先に増やして加点する。鉱石missは倍率を下げ、障害物接触だけがrunを終了する。

固定main/固有entry/local helperの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-5a4613f9-standard.json](web-5a4613f9-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
