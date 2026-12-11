---
title: "Re: W32/Badtrance — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/piece/re.html"]
status: draft
updated: 2026-10-20
---

# Re: W32/Badtrance — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。trance shooting（P/ECE）。方向keyで画面下の自機（左右）と照準を動かす。A/Bを押している間に照準を重ねたRe:や敵弾をlockし（最大8）、離すとlaserが一斉に飛んで壊す。まとめてlockするほど1つあたりの点が上がる。敵弾に1回当たると終わり。面のRe:を出し尽くすと、音楽の区切りに合わせて次の面へ進み、面数×500点。 公式page配布のsource zip（re1_0.zip）のC（gamemanager/re.cの該当部）と配布readmeを読解した。Re:の動きの乱数、地面の描画、音と画面の同期の細部、P/ECE実機での実行・戦略は未確認。player.hpは3に設定されるが参照箇所はなく、被弾1回で終わると読める。

| Path | Status | Summary |
| --- | --- | --- |
| [piece-1-0-26213285-standard.json](piece-1-0-26213285-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
