---
title: "Laser Command — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu//i/index_pc.html"]
status: draft
updated: 2026-11-05
---

# Laser Command — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。降ってくる隕石に照準を合わせ、laserを連射して壊す（1個1点）。撃っている間は照準が遅くなる。視点は一番低い隕石を追う。隕石が地表に届くとdamageが増え、3回で終了。届かれるたび他の隕石は消えて難度も少し下がる。 公式page配布のsource zip（mc_src1_0.zip）のMc.javaを読解した。Dt.java（画像data）、描画（C3D）、端末のkeyの実機挙動、配信アプリ（jar）との同一性・実行・戦略は未確認。照準の位置（scx/scy/scz）は描画処理の中で代入されている。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [iappli-1-0-4d5f99e0-standard.json](iappli-1-0-4d5f99e0-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
