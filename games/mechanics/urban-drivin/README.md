---
title: "Urban Drivin' — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu//i/index_pc.html"]
status: draft
updated: 2026-11-05
---

# Urban Drivin' — メカニクス記録

公式page配布sourceの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。車は自動で加速し、左右で道幅方向に動かし、下でbrakeをかける。curveでは速いほど外へ流され、道を外れると減速、壁に当たると速度が半分になる。gateを通るたび残り時間が延び、決まった周回を走り切れば完走、時間が尽きれば失敗。6 courseと4つの難度を選べ、完走時間の最短が記録される。得点はない。 公式page配布のsource zip（urbandrivin_src0_1.zip）のUd.javaを読解した。courseの生成（makeCourseと沿道物）、描画（C3D）、記録の保存形式、端末のkeyの実機挙動、配信アプリ（jar）との同一性・実行・戦略は未確認。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [iappli-0-1-e09133ed-standard.json](iappli-0-1-e09133ed-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
