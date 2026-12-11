---
title: "M JAMMING — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-10-23
---

# M JAMMING — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。全15項目を第二読。11確認・4不足。分類/重要typed効果と限定実frame結果は残る。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-b68fb55e-standard.json](web-b68fb55e-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：向きをorientation、回る速さをspeed、爆発の大きさをbody_size、最も近いmissileをpositionに分類。最も近いmissileによる押しは相互作用とし継続関係は無いとした。jamされたmissileが爆発を起こす役の変化を記録。 2026-10-23（著者指示、Atlas試行2）：入力と自動の両方で発動していた`jam`を、入力の`jam`（automatic=false）と半径上限での自動発動の`jam-at-limit`（automatic=true）へ分割した。 |
