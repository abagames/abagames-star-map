---
title: "ゲームメカニクス初期試行結果"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
updated: 2026-10-07
---

# ゲームメカニクス初期試行結果

[拡充方針](../../games/mechanics-data-plan.md)の初期試行を2026-10-07に実施した。**3作品・6 variantを構造化し、0.1のSchema・初期語彙・ID台帳・validatorを実装した。** [記録guide](../../games/mechanics/README.md)から全JSONへ辿れる。全522カタログ行を調査した結果ではなく、Atlas配置やSimilarity計算も今回の対象ではない。

既存カタログ、個別ページ、関連するprinciples/libraries/writingsを横断検索し、既存draftの説明を確定事実として転記しなかった。原資料の[固定snapshot](../../sources/mechanics-evidence.md)から対象コードと公式文書を読んだ。新しいMarkdownはdraftを維持し、著者に代わるdoneへの昇格は行っていない。

## 対象と検証範囲

| Work | Target | Recorded variants |
| --- | --- | --- |
| PAKU PAKU | crisp-game-lib-11-games、commit `5f2086b6d8bab3a544d5b4e244c29da451e0389c` | Web standard |
| TUMIKI Fighters | 公式tf0_21.zip、SHA-256はsnapshot.inputs.tf-code | Windows 0.21 EXTRA |
| rRootage | commit `1a4e316f0791b16492597f502426352bcacd1f89`、README ver.0.24 | NORMAL / PSY / IKA / GW |

各variantに17項目を常置し、分かった範囲だけを埋めた。実プレイは行っていない。対象コードを第一読して構造化し、第二読で数量、instance同一性、条件、処理順、mode差を照合した。機械検査はこれを代替しない。

調査範囲内confirmed/partial/未調査のセクション数。数は品質点数でも完全調査率でもない。1つのpartialには異なる大きさの未調査領域がある。

| Variant | confirmed | partial | not_investigated |
| --- | --- | --- | --- |
| PAKU PAKU | 12 | 4 | 1 |
| TUMIKI Fighters | 9 | 8 | 0 |
| rRootage NORMAL | 7 | 9 | 1 |
| rRootage PSY | 7 | 9 | 1 |
| rRootage IKA | 7 | 9 | 1 |
| rRootage GW | 7 | 9 | 1 |

## variant別要約（100〜200字）

### PAKU PAKU

押下で自動移動の向きを反転し、通常点とpower dotの回収、ghostの追跡・逃走・eyes復帰を繰り返す。自機だけが端をwarpし、power中の接触が終了から報酬へ変わる。比較には入力と自動行動の分離、境界の非対称、条件付き接触効果が使える。固定コードを確認し、外部ライブラリ内部・実プレイ・全体戦略は未調査。

根拠：[PAKU PAKUの記録](../../games/mechanics/paku-paku/web-5f2086b-standard.json)のevidenceとsurvey_scope。

### TUMIKI Fighters

敵partを壊すと別の破片が生じ、回収で別の付着武器を生成する。EXTRAの低速キーは向き固定と引き込みを兼ね、付着物の被弾・回収・攻撃を止め、周期bonusを1/5にする。比較にはinstance生成、継続関係、同一入力の複数効果が使える。公式0.21の主要コードを確認し、全敵設定・実プレイ・全体戦略は未調査。

根拠：[TUMIKI Fightersの記録](../../games/mechanics/tumiki-fighters/windows-0-21-extra.json)のevidenceとsurvey_scope。

### rRootage NORMAL

方向移動とlaser保持でbossを攻撃し、NORMALではlaserが低速移動も起こす。special保持は在庫・再使用gateを満たすとbombを消費して消弾と無敵を開始する。比較には入力の複合効果、在庫を必要とする防御、lifeとrun終了の分離が使える。固定コードを確認し、全stage生成・終了経路・実プレイは未調査。

根拠：[rRootage NORMALの記録](../../games/mechanics/rrootage/windows-1a4e316-normal.json)のevidenceとsurvey_scope。

### rRootage PSY

special保持でrollingと低速化を行い、graze幅と獲得量を増やす。弾が近接域から出ると加点とchargeが生じ、laser命中もchargeを増やし、閾値で無敵へ変換する。通常無敵中にIKA吸収へ進む分岐もコードにある。比較には近接条件と資源変換が使える。分岐の実プレイ到達頻度・全弾幕・戦略は未調査。

根拠：[rRootage PSYの記録](../../games/mechanics/rrootage/windows-1a4e316-psy.json)のevidenceとsurvey_scope。

### rRootage IKA

specialの新しい押下で属性変更timerを開始し、途中で自機属性を切り替える。同属性弾は近接域で消え、energyと得点になり、energyを消費して別のboss向けshotを自動生成する。比較には属性一致という条件と、消去・蓄積・反撃の因果鎖が使える。固定コードを確認し、全弾幕分布・実プレイ・全体戦略は未調査。

根拠：[rRootage IKAの記録](../../games/mechanics/rrootage/windows-1a4e316-ika.json)のevidenceとsurvey_scope。

### rRootage GW

回復meterが満タンの時、specialの連続保持でchargeを積み、閾値で反射と無敵を開始する。範囲内の敵弾を消して別のboss向けshotと得点を生成し、効果終了後にmeterが回復する。比較には保持gate、時間資源、別instanceへの反撃変換が使える。40moveの条件は定数からの推定 (inferred)で、実秒・実プレイ・全体戦略は未調査。

根拠：[rRootage GWの記録](../../games/mechanics/rrootage/windows-1a4e316-gw.json)のevidenceとsurvey_scope。


## 試行で確かめた比較

| 比較する構造 | 記録された差と根拠 |
| --- | --- |
| 1つの入力から複数効果 | PAKU PAKU tapは向き反転、移動は別の自動action。TUMIKI EXTRAのhold-slow-pullはslow/pull-in、NORMAL laserはlaser-fire/laser-slowへ接続する。inputのmappingとactionを比較できる。 |
| 条件付きの報酬・危険 | PAKU PAKU power中のeat-ghostと通常ghost-hitを別interactionにした。TUMIKIのpullInCnt>0は付着物被弾・回収・攻撃を停止する。条件を捨てると同じ防御カテゴリだけになってしまう。 |
| 物体の同一性 | PAKU PAKU eyesは同じenemyのstate変更。TUMIKI catchはSplinter除去→StuckEnemy生成。GW反射もFoe除去→Shot生成。同じ「変身」語では扱わない。 |
| 防御の成立資源 | NORMALはbomb在庫と再使用gate、PSYはgraze-meter→無敵、IKAは属性一致→energy→shot、GWは回復完了と連続保持→reflect。conversions/conditions/causal_relationsで差を保持できる。 |
| 損失のscope | PAKU PAKUは通常接触でrun終了。TUMIKI/rRootageはlife喪失後、予備機が尽きた時にrun終了。付着物だけの損失はlife継続。 |

この表の比較は固定コードの局所構造であり、楽しさ、最適戦略、全体生存率、作品間距離の実証ではない。参照付きの因果鎖は保存できたが、任意の条件expressionの自動的な意味同値判定は実装していない。大量比較では、タグだけの一致と、条件を原資料で比較した一致を分ける必要がある。

## 第二読で保持した相違と保留

- TUMIKIのNORMAL分岐はコードにあるが、既定値はEXTRAで、読んだboot/title経路で選択方法を確認しない。別の公開modeとして登録せずsurvey_scope.excludedへ残した。
- TUMIKIの引き込みは防護だけでなく付着物の攻撃停止を伴う。キーを離してもpullInCntが0になるまで停止が継続する。bonusはpullInRatioの状態に依存し、単なる押下状態booleanへ短縮しなかった。
- TUMIKIの付着量→rankはBulletInst.rankのENEMY分岐へ入る。全BulletMLを未調査なので、全体がどれだけ難しくなるかを定量的に主張しない。
- rRootageのPSY通常無敵中は、case内breakの位置によりIKA同属性吸収処理へ進む。コード上の観察をinvincible-fallthrough-absorbへ記録。作者の意図や実行頻度を埋めない。
- IKA/GWの敵弾処理では自機軌跡衝突がmode防御より先。接触防御が常に先に成立すると仮定せずexecutionへ保存した。
- 自機属性colorはvisibilityと異なるため、category=null、classification_status=pending、proposed_value=attributeにした。語彙へその場で追加しない。
- 原案の架空例にあったno_termination_scopesの空配列はJSONファイル側でclaim c4へ接続し、原案本文の記述は保存した。

以上の根拠は各JSONのclaim.referencesと[原bytes](../../sources/mechanics-evidence.json)。確認していない領域はgaps/excludedに残る。

## 検証結果

`python3 scripts/check-game-mechanics.py --self-test`で7記録（実在6、架空1）を検査。21種類の破損（参照欠落・参照型違い・不正Pointer・根拠欠落・推定理由欠落・未知値と空集合の混同・型/列挙値/ID/日付/版違い・架空混入・別作品variant混入等）とenum/set/vectorの不正値をすべて拒否した。正しいenum/set/vectorの3例もメモリ内で受理した。既存環境のjsonschemaによる独立したDraft 2020-12検査でも7記録を受理した。日常validatorには追加package依存を導入していない。

取得元入力からcollectorでsnapshotを再生成し、cmpでbyte一致を確認した。KB構造はcheck-kb.shで105 Markdownページ・違反0件を確認した。今回の階層化に合わせ、検査器のtype継承・階層別登録・全階層の本文ページ集計を規約と一致させた。これらはコード実行・プレイ確認の実績ではない。

## 費用と今後の展開

今回の入力は2配布archiveと公式ページ1件、既存ローカルGit1件。外部取得は既存cacheにない固定入力だけに限定した。保存した一次資料は35ファイル、255406 bytes。snapshotから再計数できる。調査工数はSchema/validatorの初回整備を含むため、作品当たりの定常費用として見積もらない。担当者別の時間計測をしていないので全作の費用は未確定。

試行直後は、次の少数作品で語彙・構造を試し、既存6 variantの詳細を必要に応じ補完する案だった。著者の2026-10-07の指示により、現在は[共通チェック表](../../games/mechanics-data-plan.md#第1段階atlas共通チェック表)に従う全ゲームの第1段階調査を優先する。全敵・全stage・全弾幕の網羅は全対象一巡まで要求せず、その後も具体的な検討で必要な領域だけを深掘りする。

方針改訂時にはTUMIKI/rRootageのmove.effectsが空など、主要ルールの記録欠落があった。その後の[第1段階着手](../../games/mechanics-stage1.md)で5 variantの移動効果と座標state、TUMIKIの該当行番号参照を補修した。他の第1段階必要slotの第二読は未完了。今回の21種類の破損検出は形式・参照等の検証であり、主要効果の意味的な網羅を保証したものではない。初期6 variantを新profile成立済みとして扱わない。

Atlas初期profileは`stage1-core-sets-v1`とし、主要ルールの8カテゴリだけを比較する。全体戦略としてのscore_survival_relation、可逆性や全敵の数値の未調査だけを配置阻害にしない。必要slotの未知・未分類・推定を既知の不存在へ変換しない。語彙attribute等の保留や異なる構造の検証は、全ゲームの第1段階調査の中で扱う。
