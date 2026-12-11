---
title: "PARALLAXIA — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
updated: 2026-11-05
---

# PARALLAXIA — メカニクス記録

2026-11-05にカタログへ追加した、agentic-gamedev-gamesの縦スクロール弾幕シューティングPARALLAXIA（2026）。固定commit `f30b52a`のsrc/simの主要ファイルと、src/main.jsの入力からstepSimへの接続を対象にした。主要ルールを語彙0.3へ接続し、必要15項目を原資料との第二読で確認済み。READMEはPARSEC47（2003）の現代的リメイクと述べるが、ルールの異なる別作品として記録し、[PARSEC47](../parsec47/README.md)の記録と併合しない。3つのモード（CLOSE・CHAIN・GRAZE）は同じvariantの設定として扱った。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-de55229d-standard.json](web-de55229d-standard.json) | draft | 移動・幅のあるショット（画面上4発まで）・押し続けるロック（最大4）と離した時のhoming laser。敵弾は24frame敵に乗る種の後に危険になり、運び手は分かれる。モードごとの倍率（CLOSEは距離、CHAINは編隊の全滅の連続、GRAZEはかすり、1〜16倍）、ボスの翼と本体、点だけの地上物、無限のSECTORと巡ごとのrank。 |

飛行パターン22種・中型8種・大型7種の各軌道、弾幕の基本形と分裂の全種、乱数分布、実行・実プレイ・戦略は後段。

## 前例への分類の統一（2026-11-05）

著者の問い（「Parsec47のリメイクとして作ったのだが、距離はそれほど近くない？」）で調べたところ、この記録の分類が既存の弾幕シューティングの記録とずれていた。著者の判断（「提案で進めよ」）で、矢印/d-padの入力を`discrete_direction`、敵弾を`projectile`と`hazard`、ショットとlaserを`projectile`と`weapon`、laserを放つ行動を（PARSEC47のLOCKと同じ）`release`に直した。ルールの読みは変えていない。AtlasでPARSEC47（LOCK）との距離は0.647から0.599になり、最近傍になった。残る差は、アイテムの廃止、ショットとロックの統合、モード別の倍率、地上物、横にずれる画面、無限のSECTORなど、リメイクで変えたルールによる。
