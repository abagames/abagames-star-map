---
title: "The Kibasen — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/free/kiba.html"]
status: draft
updated: 2026-11-05
---

# The Kibasen — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。8対8の騎馬戦。mouseを前後左右に動かして自分の騎馬を走らせ、敵に体当たりする。体当たりを受けた騎馬はよろめいて背が縮み、fieldの外でも縮み、縮み切ると退場。45秒の後に残った数の多い方が勝ち。自分が倒されても味方が勝てば次へ進む。tournamentを勝ち抜く。得点はない。 公式page配布のsource（kibsou.lzh由来の保存file）のCと配布readmeを読解した。衝突の力の配分（checkahkの後半）と騎馬ごとの能力値（teamdat）、AI（mckib）の細部、描画（assembly）、音、PC-98実機での実行・戦略は未確認。kibdatの添字の意味（[1]背の高さ、[16]元の高さ、[22]速さ、[25][26]よろめき）は代入と使用箇所からの読み取り(inferred)。

### 著者判断（2026-10-20）

配布readmeは3回戦（一回戦・準決勝・決勝）と書くが、codeには優勝表示の後にもう1試合（4試合目、相手は9番目のteam）があり、それに勝つとendingになる。2026-10-20に著者はcodeどおり4試合を規則とすると判断した（「e 4試合」）。記録の進行と終了条件はもともとcodeどおり4試合で書かれている。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

| Path | Status | Summary |
| --- | --- | --- |
| [pc98-6b19053f-standard.json](pc98-6b19053f-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
