---
title: "Building Racer — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu//i/index_pc.html"]
status: draft
updated: 2026-11-05
---

# Building Racer — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。車の周りにbuildingが生え、育ち切った後も太り続ける。隣の区画へ進むと進行方向に新しい小さなbuildingが生えるので、止まらずに走り続けて隙間を抜ける。brakeを踏むと鋭く曲がれる。生きている時間が点になり、点が増えるほどbuildingは速く太る。ぶつかると終了。 公式page配布のsource zip（bld_src1_01.zip）のJavaを読解した。描画（C3D）、端末のkey割り当ての実機挙動、配信アプリ（jar）との同一性・実行・戦略は未確認。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [iappli-1-01-902c280a-standard.json](iappli-1-01-902c280a-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
