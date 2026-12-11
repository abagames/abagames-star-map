---
title: "DAWN LINE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
---

# DAWN LINE — メカニクス記録

カタログへ追加した、agentic-gamedev-gamesの夜の反重力レースDAWN LINE（2026、推定）。固定commit `48d3526`の`docs/dawn-line/sim.js`（rulesの全体）と、`game.js`の入力から`step`への接続を対象にした。主要ルールを語彙0.6へ接続し、必要15項目を原資料との第二読で確認済み。3つのコースは、同じルールの設定として1つのvariantに含めた。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-7d582986-standard.json](web-7d582986-standard.json) | draft | 速さは10秒ごとのzoneで上がり、操作はsteerとairbrakeだけ。airbrakeを短く叩いてsteerするとdriftになり、steerで抑えられない深い角を回れる。energyはzoneの速さを下回る間に減り、上回る間（padの加速など）に増える。壁は角度でenergyを失う。energy 0で終わり、zone 100の夜明けで完了し、残ったenergyが1につき2000点になる。 |

場面ごとの地形と物、道の生成の分布、実行・実プレイ・戦略は後段。
