---
title: "EMBER HAWK — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
---

# EMBER HAWK — メカニクス記録

カタログへ追加した、agentic-gamedev-gamesのボクセル縦スクロールシューティングEMBER HAWK（2026、推定）。固定commit `48d3526`の`docs/ember-hawk/main.js`（rulesの主要関数）と`levels.js`（7面の値）を対象にした。主要ルールを語彙0.6へ接続し、必要15項目を原資料との第二読で確認済み。3つの船、通常の順とREVERSEは、同じルールの設定として1つのvariantに含めた。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-de9a338c-standard.json](web-de9a338c-standard.json) | draft | 自機は動くだけで、5方向の扇を自動で撃つ。画面上のショットに上限があり、敵に近いほど早く次を撃てる。倒した点は画面に入ってから早いほど×4に近く、氷・油井・森で倒すと倍率がつく。弾か空の敵の体で1機失い、点は減らない。7面のrunで、各面の終わりのbossは部品を壊せて、45秒で去る。0機でCONTINUEすると点が0に戻る。 |

面ごとの敵・boss・仕掛けの個々、乱数分布、実行・実プレイ・戦略は後段。
