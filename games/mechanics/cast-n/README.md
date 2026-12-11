---
title: "CAST N — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-22
---

# CAST N — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。同commit entry/linked1.0.2 engineのcacheを照合し全15項目第二読済み。11確認・4不足。主要分類/重要typed効果と限定実frame結果不足を保持。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-0cf8a3eb-standard.json](web-0cf8a3eb-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：水面の高さをposition、糸の段階をmodeに分類し、castをplayerの行動（上限での投げは条件）とした。岸での停止と糸・針に触れた魚の扱いを記録。 |

全15項目第二読（2026-10-08）。20node nextNode参照と魚消費→score/倍率/waterYを接続。魚は保存capture参照を持たない。手動release/上限auto castのautomaticフラグ、水位/phase分類と重要typed効果補完を残す。
