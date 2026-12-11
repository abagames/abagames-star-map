---
title: "ゲームメカニクス第1段階調査記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://github.com/abagames/crisp-game-lib/tree/4042498623a174c30dc553acfcb11487eb888f51", "https://github.com/abagames/1x111/blob/2afae37919f5d8db9d98f6eb04fa61e966f0eda8/src/gameList.ts", "https://www.asahi-net.or.jp/~cs8k-cyu/palm/oncrdon.html", "https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/index_e.html", "https://www.asahi-net.or.jp/~cs8k-cyu/waba_ruputer/", "https://www.asahi-net.or.jp/~cs8k-cyu/windows/ttn_e.html", "https://www.asahi-net.or.jp/~cs8k-cyu/windows/gr_e.html", "https://www.asahi-net.or.jp/~cs8k-cyu/ww/noiz.html", "https://www.asahi-net.or.jp/~cs8k-cyu/palm/noiz.html", "https://www.asahi-net.or.jp/~cs8k-cyu/java/noiz.html"]
status: draft
updated: 2026-11-07
---

# ゲームメカニクス第1段階調査記録

[調査方針](mechanics-data-plan.md)に従い、全ゲームを一巡するための調査台帳を作り、既存記録の主要効果を補修して未調査作品へ進めた。**全対象の第1段階調査は2026-10-22に完了した。** 対象の508候補（全537候補から対象外29を除く）は全て必要15項目を確認し、記録した実523 variantは全て第二読を終えた。これは採用範囲の必要項目の確認が済んだという意味で、詳細な数値・稀な例外・全敵全stageの網羅、Atlas射影、因果関係・ハードウェアの特徴・派生パターンの調査は含まない（別の工程として残る）。資料の残っていない4作品（PingPongDash、SPRINGING TREE、BOUNCY BALLS、ROBOT SWARM）は著者の言明だけが根拠で実装は未確認、逆コンパイルAS 4作品は(unverified)を付けたまま確定（著者判断）。作品ごとの調査と日付の付いた経過の記録は、2026-11-07に[archive/mechanics-stage1-log-2026-11-07.md](../archive/mechanics-stage1-log-2026-11-07.md)へ移した（当時の件数を含む）。初期3作品の試行結果は[別の記録](../docs/history/mechanics-pilot.md)を維持する。

## 最終の到達状態

### 2026-11-07の再集計

正本JSONから数え直した値。候補は作品数と同義ではなく、variant集計とも区別する。

- [対象台帳](mechanics/stage1-targets.json)：539候補。required_items_confirmed 510、out_of_scope 29。不足・started・資料未到達は0。2026-10-22の537候補から、2026-11-05のカタログ追加で2候補が増えた（[カタログ](catalog.md)）。
- [項目別チェック](mechanics/stage1-checks.json)：実521 variant（511作品）。すべて必要項目確認済み・第二読completed・profile eligible。2026-10-22の523 variantより2少ない。増減の内訳は[作業ログ](../archive/mechanics-stage1-log-2026-11-07.md)の2026-10-23以降の段落にあるが、ここでは照合していない。
- 型付き記録：実521件と架空例1件。[資料snapshot](../sources/mechanics-stage1-survey.md)は527 route、2,566 source。

### 完了時（2026-10-22）の記録

旧引き継ぎ文書の「現在の進捗」節から、完了時の値をそのまま移した（2026-11-07）。

[対象台帳](mechanics/stage1-targets.json)の537候補は次の状態。候補は作品数と同義ではなく、variant集計とも区別する。

| stage1_status | 候補数 | 意味 |
| --- | ---: | --- |
| required_items_confirmed | 508 | 採用範囲の必要15項目を確認済み |
| required_items_incomplete | 0 | 必要項目に不足が残る |
| started | 0 | 着手済みだが必要項目確認は未完了 |
| source_unavailable | 0 | 資料未到達として記録 |
| out_of_scope | 29 | 対象外として記録 |

[項目別チェック](mechanics/stage1-checks.json)は523実variant分。523が必要項目確認済み、0が不足あり、0がstarted。第二読は523 completed、0 not_completed。対象台帳とチェック表では集計単位が違うため、不足件数の一致を目的とした改変はしない。（2026-10-22、ROBOT SWARM追加後の値）

型付きJSONは実523 variantと架空例1件の計524記録。作品入口の集計は504作品（2026-10-20にrewindersを2作品へ分割）。資料調査snapshotは525 route、2540 source。（2026-10-22の値）資料取得・文章での読解・型付き接続・第二読・必要項目確認・Atlas射影は別の工程である。**第1段階は2026-10-22に完了した（著者の判断で「未完了」を書き換え）。** 対象の508候補（全537候補から対象外29を除く）は全て必要15項目を確認し、記録した実523 variantは全て第二読を終えた。これは採用範囲の必要項目の確認が済んだという意味で、詳細な数値・稀な例外・全敵全stageの網羅、Atlas射影、因果関係・ハードウェアの特徴・派生パターンの調査は含まない（別の工程として残る）。資料の残っていない4作品（PingPongDash、SPRINGING TREE、BOUNCY BALLS、ROBOT SWARM）は著者の言明だけが根拠で実装は未確認、逆コンパイルAS 4作品は(unverified)を付けたまま確定（著者判断）。

保存main.jsを持つ294対象には全件、完全なupdateソースの第一読記録がある。complete_game_update_source_readを持つ全対象の既報441件はmain.jsの件数ではない。取得済み・第一読済みでも、型付き記録や15項目が未完了の対象は残る。

## 残る工程

詳細な数値・稀な例外・全敵全stageの網羅、因果関係・ハードウェアの特徴・派生パターンの調査は、別の工程として未着手（[BACKLOG](../BACKLOG.md)の「Verification and coverage」）。Atlasの生成とビューアは[拡張案](../docs/history/atlas-plan-and-trials.md#aba-games-atlas-ビューア拡張案)に従う別作業。記録の更新方法・検査・正本ファイルは[メカニクス記録の入口](mechanics/README.md)にある。

## 経過の記録

- [archive/mechanics-stage1-log-2026-11-07.md](../archive/mechanics-stage1-log-2026-11-07.md)：このページに2026-10-07〜2026-11-06に書かれた作品別の調査記録と経過、およびメカニクス記録の入口に積み重なっていた経過。
- [archive/mechanics-stage1-handoff-2026-11-07.md](../archive/mechanics-stage1-handoff-2026-11-07.md)：別セッションへの引き継ぎ文書（2026-10-12〜2026-11-05）。
- [archive/backlog-progress-log-2026-11-05.md](../archive/backlog-progress-log-2026-11-05.md)：BACKLOGに書かれていた同時期の経過。
- [archive/mechanics-vocabulary-pass-2026-11-05.md](../archive/mechanics-vocabulary-pass-2026-11-05.md)：語彙の整理（2026-10-23〜11-05）。
