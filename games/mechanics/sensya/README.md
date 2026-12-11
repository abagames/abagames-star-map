---
title: "Sensya — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java/Sensya/Sensya.html"]
status: draft
updated: 2026-11-05
---

# Sensya — メカニクス記録

公式pageのapplet class（CFRで逆コンパイル）と公式pageの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。button 1つの対戦。橋の両側から向かい合って進む戦車が、どちらも弾を1発しか持たない。clickで撃ち、引き付けすぎると自動で撃つ。弾は飛ぶほど横へずれ、相手の位置でずれが小さければ命中し、その時の距離の2乗に比例した点が入る（遠いほど高い）。外れると、また両方が近づく。5回戦の合計でCOMと勝敗を決める。PC-6001/8001のマイコンマンガ「走れ！Tiny」収録作のJava版。 公式pageのappletのclass（Sensya/SnMain/Tank/Sabot）をCFR 0.152で逆コンパイルしたJavaと公式pageを読解した。逆コンパイル結果は原ソースではなく、SnMain.moveにはCFRが構造化しきれなかったgotoが残る。描画用class、appletの実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [java-cb9c459b-standard.json](java-cb9c459b-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
