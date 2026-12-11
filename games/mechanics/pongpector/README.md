---
title: "pongpector — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/pongpector"]
status: draft
updated: 2026-10-13
---

# pongpector — メカニクス記録

保存commitのC# sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。Unityのinspectorの中で遊ぶPong。上下2本のracketをsliderで動かしてballを打ち返す。打つたび、その時に場にあるballの数が点になり、ballは時間で増える。上下へ逃すと残りが減り、3回で終了。同じcomponentを重ねると場が縦につながる。 保存commit c9674d3のC# sourceを読解した。Unity editor内部（Inspectorの更新頻度、component順）、scene/prefabの初期構成、描画utility、実行、戦略は未確認。Unityのcustom inspectorの中で動く作品で、build済みの配信物はない。

| Path | Status | Summary |
| --- | --- | --- |
| [unity-167ae10a-standard.json](unity-167ae10a-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
