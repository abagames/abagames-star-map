---
title: "ゲームメカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
updated: 2026-11-07
---

# ゲームメカニクス記録

[拡充方針](../mechanics-data-plan.md)に従う、手で検証する構造化記録。全対象の第1段階調査は2026-10-22に完了した。2026-11-07の再集計では、[対象台帳](stage1-targets.json)の539候補のうち510候補が必要15項目確認済み・29候補が対象外、[項目別チェック](stage1-checks.json)の実521 variant（511作品）はすべて必要項目確認済み・第二読済み、型付き記録は実521件と架空例1件。最終の到達状態、範囲と限界は[第1段階調査記録](../mechanics-stage1.md)、初期3作品の試行は[初期試行結果](../../docs/history/mechanics-pilot.md)にある。調査の経過（作業ログ）は[archive/mechanics-stage1-log-2026-11-07.md](../../archive/mechanics-stage1-log-2026-11-07.md)、旧引き継ぎ文書は[archive/mechanics-stage1-handoff-2026-11-07.md](../../archive/mechanics-stage1-handoff-2026-11-07.md)に移した（2026-11-07）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [schema.json](schema.json) | draft | JSON Schema Draft 2020-12、schema_version 0.1。17セクション、型・初期語彙・必須フィールド。 |
| [vocabulary.json](vocabulary.json) | draft | vocabulary_version 0.6。0.1〜0.5対応を保持。0.6（2026-11-06著者判断）で操作の目的purposeとゲーム単位のmechanic_tags（著者の2023年のタグのうち自機・武器・障害物・規則と場の空間・形の70タグ）を追加。0.2で状態4分類、0.3（2026-10-20著者判断）で役・関係・状態・修飾・値型sequence、0.4（2026-11-05著者判断）でtriggerのperiodic、0.5（同日）でstateのdistanceを追加。版別検査、原資料確認後のみ移行。未採用分類はpending。 |
| [registry.json](registry.json) | draft | 明示的に割り当てた恒久作品ID、variant ID、既存catalog work IDの対応。 |
| [stage1-targets.json](stage1-targets.json) | draft | 全527カタログ行（2026-11-05に5行追加、うち3行は既存の補足候補と結んだ）と既知の追加候補。型・同一性・到達状態・追加履歴と1x111の題名照合。 |
| [stage1-survey-notes.json](stage1-survey-notes.json) | draft | 新規527候補（2026-11-05にPARALLAXIA・PILEUPを追加）の資料取得・初期文書読解・対象分類。初回履歴と継続ソース読解268候補・文書読解9候補。496実variant中490は全slot第二読済み、399は必要項目確認済み。他作品の型付き接続/第二読は残る。 2026-10-20：公式紹介pageだけの22候補にcode読解（Suzuriは文書読解）を追加。 |
| [stage1-checks.json](stage1-checks.json) | draft | 共通profileの必要slot、採用Pointer/record ID/claim、scope、第二読と不足。射影とは別。 |

作品別の入口：[PAKU PAKU](paku-paku/README.md)、[TUMIKI Fighters](tumiki-fighters/README.md)、[rRootage](rrootage/README.md)、[GROWTH](growth/README.md)、[UP 1 WAY](up-1-way/README.md)、[THUNDER](thunder/README.md)、[FLIP O](flip-o/README.md)。[架空例](example-step/README.md)はrecord_kindで実記録と区別する。

## 第1段階の調査とAtlasへの接続

2026-10-07の著者指示により、全ゲームの第1段階調査を優先する。[調査範囲と共通チェック表](../mechanics-data-plan.md#第1段階atlas共通チェック表)を正本とし、Atlas初期profileは`stage1-core-sets-v1`。全敵・全stage・全弾幕調査は要求しない。

17セクションは維持するが、主要ルールの範囲内の必要slotを確認し、範囲外の詳細はgaps/excludedへ残す。入力・行動・状態変化・得点/進行/終了の既知の因果経路を構造化し、move.effects等の記録欠落を放置しない。snapshot再生成とJSON検査合格は、第1段階の必要項目確認済みやAtlas配置可能を自動的に意味しない。

全対象を一巡した状態、必要slotの確認状態、Atlasのexplicit限定profile成立、射影成功を区別する。チェック表と採用scope/record ID/Pointer/claimは、Schema 0.1の既存coverageを上書きせず別のチェック記録で管理する。今回の調査で手動チェック記録とその整合検査を実装した。意味的網羅の自動判定・feature manifest生成・Atlas生成器は未実装。範囲限定のチェック結果をゲーム全体の不存在やdoneへ読み替えない。

## 保存・識別規則

保存先は`games/mechanics/<game_id>/<variant_id>.json`。IDはregistryに明示的に割り当て、タイトル・URL変更で再生成しない。名前の似た作品・移植版を自動併合しない。カタログ対応は既存年代配置CSVのwork IDを照合したもの。CSV自体は変更しない。各variantは完全レコードを持ち、実行時継承や差分合成を使わない。

調査JSON・語彙・Schema・registryは手で維持する。原資料の選択ファイルだけを[再生成可能なsnapshot](../../sources/mechanics-evidence.md)へ分離した。原資料の再収集は調査JSONを上書きしない。`game.year`は今回nullにし、`chronology_refs`のwork IDで既存台帳を参照する。取得日・コミット日を公開日に読み替えない。

## 0.1の型の具体化

元の0.1-draft案の初期語彙は維持した。実装する際に曖昧だった以下の型を具体化した。元案の架空例はそのまま保存し、JSONファイル版だけ0.1へ移した。

- duration/window/frequency/delay：`{value: number|null, unit: string|null, expression?: string|null}`。実秒が分からなければmove-call等の確認済み内部単位を使う。
- effectの量：対象stateのunitを使い、`value_mode`でset/add/subtract/multiplyを分ける。spawnのvalueは個数、位置は任意の`spawn: {count, position_refs, position_expression, description}`で保持する。
- mappingの方向等：任意の`parameters: [{name, value, expression, description}]`。値を入力カテゴリへ混入しない。
- `no_termination_scopes`：`[{scope, description, evidence_ids}]`。`penalties_without_termination`：`[{refs, continues_scope, description, evidence_ids}]`。
- `hardware.exploited_as`：`{description, refs}`。distribution.parametersは資料の分布に従うobjectまたはnull。
- lifecycleの集合も不明ならnull。未知の値を空配列やfalseへ変換しない。stateのcategoryが分類保留ならnullとpending/proposed_value/classification_reasonを持つ。

`inferred`は推定理由と根拠が必須。解釈パターンはinferred claimへ接続する。`confirmed`は限定した調査範囲を確認した意味で、プレイ済みや全作品の全ルールを保証しない。partial/gapsとsurvey_scopeを常に併読する。

## 検証と更新

```sh
python3 scripts/check-stage1-survey.py
python3 scripts/check-game-mechanics.py --self-test
python3 scripts/check-stage1-research.py --self-test
python3 scripts/check-game-chronology.py
```

前者は読み取り専用・Python標準ライブラリのみ。Schemaの使うキーワードを限定して評価し、未対応キーワード追加時は失敗する。外部の標準JSON Schema validatorでもschema.jsonを利用できる。ID・参照型・根拠・JSON Pointer・型付き初期値・registry・キャッシュhashは追加検査で確認する。意味のあるvariant分割、因果の正しさ、二重計上は人が原資料との第二読で確認する。

stage1検査も読み取り専用。カタログ保持、対象・チェック記録の対応、record hash、必要slot、採用Pointer/claim、分類保留を確認する。原資料の意味的網羅を自動認定しない。対象台帳は手で更新し、再生成で到達状態を消さない。

架空例はvalidatorの対象に含め、研究集計は`record_kind == "researched"`だけを対象にする。要約は[試行結果](../../docs/history/mechanics-pilot.md)にJSONとは別に置く。将来作品が増えたら各作品のguideに要約を置き、結果ページの一覧を全作カタログへ拡張しない。

Schema・語彙変更はversionを上げ、旧値との対応をvocabulary.changesに保存する。0.1は初期試行の実装版であり、最終分類や著者によるdraft→done承認ではない。

4本とも終了コードを確認する（KB内にあった時期の4本目は `check-kb.sh` だった。独立リポジトリでは年代台帳の検査に替えた。2026-12-11）。検査が非同期で実行中なら、返されたプロセスhandleを最後まで追い、途中の出力だけで合格としない。これらは構造・参照・根拠hash・台帳等の整合検査であり、意味的網羅は原資料との確認が必要（旧引き継ぎ文書から移した。2026-10-13時点で4本の合計は2分を超えた）。

## 記録を更新するときの注意

旧引き継ぎ文書の「更新時の注意と検査」から、現在も有効な規則を移した（2026-11-07）。

- 根拠claimは原資料の登録済み位置に接続する。JSON Pointerが実際の記録対象を指すことを確認する。stateの誤分類を関係や入力変換へ整理する場合は、旧記録の意味・訂正履歴を保存し、残った参照を修正する。effectのsetとaddを区別し、interactionとscoringの同じ加点を別イベントとして二重計上しない。
- Schemaと語彙の版の対応を守る（現行は[vocabulary.json](vocabulary.json)の版）。独断で分類語彙を増やさず、変更が必要なら計画と版管理に従う。分類保留・資料未到達を確認済みへ読み替えない。Markdownのdraftからdoneへの昇格は著者の判断であり、15項目確認済みを理由に自動昇格しない。
- recordを変更したら、[項目別チェック](stage1-checks.json)の`record_sha256`とslotの`record_ids`/`claim_ids`を更新し、対象status、`structured_followups`、関連READMEを整合させる。過去の記録の数字を、現在値に合わせて書き換えない。
- 作業ログは1か所にだけ書く（[CONVENTIONS.md](../../CONVENTIONS.md)の「Work logs」）。このページには結論と現在の状態だけを書く。

## 作業の正本と保存資料

- [stage1-targets.json](stage1-targets.json)：candidates配列。対象・同一性・状態・record_paths・stop_reason
- [stage1-checks.json](stage1-checks.json)：variants配列。15項目、採用Pointer/claim、第二読、record hash、profile状態
- [stage1-survey-notes.json](stage1-survey-notes.json)：notes配列。取得と第一読の履歴、継続読解、不足
- [資料snapshot](../../sources/mechanics-stage1-survey.json)：sources・routes。URL、revision、原資料hash、圧縮payloadと到達経路
- [資料調査の説明](../../sources/mechanics-stage1-survey.md)：snapshotの収集範囲・方法・限界
- [初期根拠資料](../../sources/mechanics-evidence.md)：初期pilot等の保存根拠の入口
- [registry.json](registry.json)：恒久game/variant IDとcatalog対応
- [schema.json](schema.json)、[vocabulary.json](vocabulary.json)：型、参照、分類語彙

各作品の記録は `games/mechanics/<game_id>/<variant_id>.json`、入口は同ディレクトリのREADME。記録の `sources` と `evidence.items` から正しい原資料・位置・根拠をたどる。原資料は資料snapshotの圧縮payloadとbyte hashから復元でき、`/tmp`の作業ファイルには依存しない。調査中に`/tmp`で使った作成・取得スクリプトは追記や修正前の状態を含むため、再実行しない（正本JSONを直接補修する）。

## 共通15項目

定義・必要性・完了判断は[調査計画の「第1段階Atlas共通チェック表」](../mechanics-data-plan.md#第1段階atlas共通チェック表)が正本。チェックJSONのslot名は以下。

| 分野 | slot |
| --- | --- |
| Input | gameplay_mappings |
| Actions | functional_actions |
| Interactions | main_interactions、ongoing_relationships |
| Role transitions | same_instance_changes |
| Resource conversion | main_state_categories、inputs_outputs_consumption |
| Space/Time | space_and_persistence、time_and_timing |
| Scoring | score_triggers、score_modifiers |
| Progression | structure、advancement、difficulty、termination_and_penalties |

`confirmed` と調査範囲を明示した `known_absent` を、不足・未調査から区別する。全15項目と第二読の確認を根拠にprofile状態を更新する。分類保留を既知の不存在へ変換しない。JSON検査合格、資料一巡、explicit限定profile成立、Atlas射影成功、Markdownのdoneはそれぞれ異なる判断である。

## 作品別入口

全512作品の入口（`<game_id>/README.md`）。題名の順。各入口から型付き記録（`<variant_id>.json`）と根拠へ進む。2026-11-07に、それまで経過ログの中に散らばっていたリンクをこの索引にまとめた。

**A**：[A7Xpg](a7xpg/README.md)、[ACCEL B](accel-b/README.md)、[AERIAL BAR](aerial-bar/README.md)、[ALPINE ZONE](alpine-zone/README.md)、[AmidaDaMida](amidadamida/README.md)、[ANT LION](ant-lion/README.md)、[ARC SPIN](arc-spin/README.md)、[ARCFIRE](arcfire/README.md)、[astball](astball/README.md)、[ATTT](attt/README.md)

**B**：[B BLAST](b-blast/README.md)、[B CANNON](b-cannon/README.md)、[B MATH](b-math/README.md)、[B WALLS](b-walls/README.md)、[bacrush](bacrush/README.md)、[BADDALION](baddalion/README.md)、[BALANCE](balance/README.md)、[BALL TOUR](ball-tour/README.md)、[BallBlast](ballblast/README.md)、[BALLOON](balloon/README.md)、[BALLOON BURROWER](balloon-burrower/README.md)、[BALLOON TARGET](balloon-target/README.md)、[BALLS BOMBS](balls-bombs/README.md)、[BAMBOO](bamboo/README.md)、[BARGE HOP](barge-hop/README.md)、[BAROLL](baroll/README.md)、[Barrage Reactor](barrage-reactor/README.md)、[BASERUNNER DASH](baserunner-dash/README.md)、[beanball](beanball/README.md)、[BLADE DANCER](blade-dancer/README.md)、[Blasnake](blasnake/README.md)、[Blaze Thrust](blaze-thrust/README.md)、[BLINK SCOPE](blink-scope/README.md)、[BLOCK STACKER](block-stacker/README.md)、[BLOCKS FLYING AT ME](blocks-flying-at-me/README.md)、[BOARD SURF](board-surf/README.md)、[BOARDING](boarding/README.md)、[BOMB RAIN](bomb-rain/README.md)、[BOMB UP](bomb-up/README.md)、[BONG](bong/README.md)、[BOOMERANG DEFENSE](boomerang-defense/README.md)、[BOTTOP](bottop/README.md)、[BOUNCE RISE](bounce-rise/README.md)、[BOUNCY BALLS](bouncy-balls/README.md)、[BOX SNAKE](box-snake/README.md)、[boxed](boxed/README.md)、[boxinbox](boxinbox/README.md)、[boxpress](boxpress/README.md)、[BREED C](breed-c/README.md)、[BRIDGE CROSS](bridge-cross/README.md)、[BS FISH](bs-fish/README.md)、[Bubble Ascent](bubble-ascent/README.md)、[BUBBLE CONNECTION](bubble-connection/README.md)、[Building Racer](building-racer/README.md)、[Burger Stack](burger-stack/README.md)

**C**：[C NODES](c-nodes/README.md)、[C TOWER](c-tower/README.md)、[CALC +-*/](calc/README.md)、[CAR GATE](car-gate/README.md)、[CARD Q](card-q/README.md)、[carpieces](carpieces/README.md)、[Cartographer's Expedition](cartographers-expedition/README.md)、[CAST N](cast-n/README.md)、[Catalyst Reaction](catalyst-reaction/README.md)、[CATAPULT](catapult/README.md)、[CATCHING WHEEL](catching-wheel/README.md)、[CATE P](cate-p/README.md)、[CAUGHT IN THE MIDDLE](caught-in-the-middle/README.md)、[Chain Circuit Vault](chain-circuit-vault/README.md)、[CHAIN DRIFT](chain-drift/README.md)、[CHALKBOARD](chalkboard/README.md)、[CHARGE BEAM](charge-beam/README.md)、[CHARGE RUSH](charge-rush/README.md)、[CHARGE SEVEN](charge-seven/README.md)、[CIRCLE TRIANGLE CROSS](circle-triangle-cross/README.md)、[CIRCLE W](circle-w/README.md)、[CircleCycle](circlecycle/README.md)、[CLEAN ROBO](clean-robo/README.md)、[CLEANER](cleaner/README.md)、[CLING HOP](cling-hop/README.md)、[CLOCK JUMP](clock-jump/README.md)、[CLOCK TURRET](clock-turret/README.md)、[COLOR ROLL](color-roll/README.md)、[COMET SLASH](comet-slash/README.md)、[commandmissile](commandmissile/README.md)、[Comraid](comraid/README.md)、[CONNECTED NODES](connected-nodes/README.md)、[CONSOMATON](consomaton/README.md)、[COT OFF LINE AMEBA](cot-off-line-ameba/README.md)、[COUNT](count/README.md)、[COUNTER B](counter-b/README.md)、[CRISS CROSS BOMB](criss-cross-bomb/README.md)、[CROSS CANNON](cross-cannon/README.md)、[CROSS LINE](cross-line/README.md)、[CYWALL](cywall/README.md)

**D**：[D FIGHT](d-fight/README.md)、[D LASER](d-laser/README.md)、[D MISSILE](d-missile/README.md)、[D PISTOLS](d-pistols/README.md)、[DANCE ON RADAR](dance-on-radar/README.md)、[DANGO](dango/README.md)、[DARK CAVE](dark-cave/README.md)、[DARK SORT](dark-sort/README.md)、[DARUMATRON](darumatron/README.md)、[DEADLY BALLS BOUNCE](deadly-balls-bounce/README.md)、[DefeatMe](defeatme/README.md)、[DEFRAG MAN](defrag-man/README.md)、[DESCENT S](descent-s/README.md)、[DETERMINISTIC PANELS](deterministic-panels/README.md)、[DIE IN EXTENDING](die-in-extending/README.md)、[DIGI10](digi10/README.md)、[dimcom](dimcom/README.md)、[DINO'S DESERT DASH](dinos-desert-dash/README.md)、[DIVARR](divarr/README.md)、[DOCKING](docking/README.md)、[DON’T SEE ME](dont-see-me/README.md)、[DOSHIN](doshin/README.md)、[DOT CAR](dot-car/README.md)、[downward](downward/README.md)、[DRAFT LINE](draft-line/README.md)、[DRUNK TILT](drunk-tilt/README.md)、[DUAL PISTOLS RG](dual-pistols-rg/README.md)

**E**：[EAROCK](earock/README.md)、[EARTH DEFENSE STICKS](earth-defense-sticks/README.md)、[Echo Bridge](echo-bridge/README.md)、[ELASTIC HERO](elastic-hero/README.md)、[ELECTRON STREAM](electron-stream/README.md)、[EMBATTLED](embattled/README.md)、[ENVIRON](environ/README.md)、[Example Step（架空）](example-step/README.md)、[EXPAND BOXES](expand-boxes/README.md)、[exvert](exvert/README.md)

**F**：[FALL BOUNCE](fall-bounce/README.md)、[fallingboot](fallingboot/README.md)、[Fangs Out](fangs-out/README.md)、[Fangs Out 2](fangs-out-2/README.md)、[FEEDING FRENZY](feeding-frenzy/README.md)、[FIGURE OF EIGHT](figure-of-eight/README.md)、[FIND A STAR](find-a-star/README.md)、[FISH GRILL](fish-grill/README.md)、[FLIP O](flip-o/README.md)、[FLIPBOMB](flipbomb/README.md)、[FLOATER](floater/README.md)、[FLOORS 5](floors-5/README.md)、[FLY LIGHT](fly-light/README.md)、[FOOSAN](foosan/README.md)、[FOOT LASER](foot-laser/README.md)、[FOOT STEP](foot-step/README.md)、[FORFOUR](forfour/README.md)、[formula](formula/README.md)、[FRACAVE](fracave/README.md)、[FRIENDLY FIRE](friendly-fire/README.md)、[FROM FOUR SIDES](from-four-sides/README.md)、[FROM TWO SIDES](from-two-sides/README.md)、[FROOOOG](froooog/README.md)、[fukuro](fukuro/README.md)、[FUTURE WAKE](future-wake/README.md)

**G**：[G PRESS](g-press/README.md)、[G TAIL](g-tail/README.md)、[GearToyGear](geartoygear/README.md)、[GEMINI YOU DO](gemini-you-do/README.md)、[GEOCENT](geocent/README.md)、[GEOERASE](geoerase/README.md)、[GEYSER HOP](geyser-hop/README.md)、[GHOST HOP](ghost-hop/README.md)、[GLOOP](gloop/README.md)、[GOLFME](golfme/README.md)、[GRAPPLING H](grappling-h/README.md)、[GRAVELER](graveler/README.md)、[GRAVITY BOMB](gravity-bomb/README.md)、[GRAVITY BUBBLE](gravity-bubble/README.md)、[GRAVITY DRIFT](gravity-drift/README.md)、[GRAVITY PUSHPULL](gravity-pushpull/README.md)、[GRAVITY WELL](gravity-well/README.md)、[GRENADIER](grenadier/README.md)、[GROWN RACKETS](grown-rackets/README.md)、[GROWTH](growth/README.md)、[Gunroar](gunroar/README.md)

**H**：[HAKOSAN](hakosan/README.md)、[HAVE IT COMING](have-it-coming/README.md)、[HEAD RUSH](head-rush/README.md)、[HEXMIN](hexmin/README.md)、[HIT BLOW UP](hit-blow-up/README.md)、[HOARD SPOUT](hoard-spout/README.md)、[HOLE ESCAPE](hole-escape/README.md)、[HOLES](holes/README.md)、[HOPPIN HAZARDS](hoppin-hazards/README.md)、[HOPPING P](hopping-p/README.md)、[Hopway](hopway/README.md)、[HYPER LASER](hyper-laser/README.md)

**I**：[I SLASH](i-slash/README.md)、[I'M FRONTLINE](im-frontline/README.md)、[IMBALL](imball/README.md)、[IN AND OUT](in-and-out/README.md)、[IN TOW](in-tow/README.md)、[INF RANGE](inf-range/README.md)、[Inf-regex-q](inf-regex-q/README.md)、[INKINH](inkinh/README.md)、[inoutcar](inoutcar/README.md)、[INTERSPACE](interspace/README.md)、[INVINCIBLE MAN](invincible-man/README.md)、[INVORB](invorb/README.md)、[ITEMS FOR YOU AND ME](items-for-you-and-me/README.md)

**J**：[Jet Stream](jet-stream/README.md)、[JEX](jex/README.md)、[JUGGLING ACT](juggling-act/README.md)、[JUGGLING CHAIN](juggling-chain/README.md)、[JUJUMP](jujump/README.md)、[JUMP AND LASER](jump-and-laser/README.md)、[JUMP GAME](jump-game/README.md)、[JUMP ON](jump-on/README.md)、[JUMPINBOX](jumpinbox/README.md)

**K**：[KELP CLIMBER](kelp-climber/README.md)、[KITE](kite/README.md)、[KITE MASTER](kite-master/README.md)、[KNIGHT VS. PAWNS](knight-vs-pawns/README.md)

**L**：[L RAIN](l-rain/README.md)、[L.A.2](l-a-2/README.md)、[Labyracer](labyracer/README.md)、[LADDER DROP](ladder-drop/README.md)、[Laser Command](laser-command/README.md)、[LASER FORTRESS](laser-fortress/README.md)、[LASER GRAZE](laser-graze/README.md)、[LASER WINDER](laser-winder/README.md)、[LaserShield](lasershield/README.md)、[LAVA SURFING](lava-surfing/README.md)、[Least Best Room](least-best-room/README.md)、[LEFT RIGHT HAND RULE](left-right-hand-rule/README.md)、[LeftRedRightBlue](leftredrightblue/README.md)、[LEVITATION](levitation/README.md)、[LIE DOWN](lie-down/README.md)、[LIFT UP](lift-up/README.md)、[LIGHT DARK](light-dark/README.md)、[LINE B](line-b/README.md)、[lineart](lineart/README.md)、[LLAND](lland/README.md)、[LOCK ON TO ALL OF THEM](lock-on-to-all-of-them/README.md)、[LONG EDGE WINS](long-edge-wins/README.md)、[LURE AWAY](lure-away/README.md)

**M**：[M FIELD](m-field/README.md)、[M JAMMING](m-jamming/README.md)、[M RIDER](m-rider/README.md)、[Machiko Make](machiko-make/README.md)、[MAGNET BLOCKS](magnet-blocks/README.md)、[MAGNETIC ACTION](magnetic-action/README.md)、[MAGNETIC PENDULUM](magnetic-pendulum/README.md)、[MAKE MAZE](make-maze/README.md)、[Marble Bounce](marble-bounce/README.md)、[Masashikun Hi!](masashikun-hi/README.md)、[Mazer Mayhem](mazer-mayhem/README.md)、[MAZTIC](maztic/README.md)、[METEO PLANET](meteo-planet/README.md)、[METEORITE](meteorite/README.md)、[METEORITE（PC-6001）](meteorite-pc6001/README.md)、[MICROBIAL FOCUS](microbial-focus/README.md)、[MIRROR FLOOR](mirror-floor/README.md)、[MIRROR MARBLE](mirror-marble/README.md)、[MISSILE COMES BACK TO ME](missile-comes-back-to-me/README.md)、[MISSILE GUIDE](missile-guide/README.md)、[MOLE N](mole-n/README.md)、[MONJUM](monjum/README.md)、[MONKEY T](monkey-t/README.md)、[MORTAR](mortar/README.md)、[Mu-cade](mu-cade/README.md)

**N**：[Nametry](nametry/README.md)、[NEON POLLINATOR](neon-pollinator/README.md)、[NO BULLET NO DEATH](no-bullet-no-death/README.md)、[Noiz (Java)](noiz-java/README.md)、[Noiz (Palm)](noiz-palm/README.md)、[Noiz (WonderSwan)](noiz-wonderswan/README.md)、[Noiz2 (Java)](noiz2-java/README.md)、[Noiz2 (PocketCosmo)](noiz2-pocket-cosmo/README.md)、[Noiz2sa](noiz2sa/README.md)、[NOT TURN](not-turn/README.md)、[NS CLIMB](ns-climb/README.md)、[NUMBER BALL](number-ball/README.md)、[NUMBER LINE](number-line/README.md)

**O**：[ocwalls](ocwalls/README.md)、[ON PIKE](on-pike/README.md)、[ORBIT GRAZER](orbit-grazer/README.md)、[Orbit Jumper](orbit-jumper/README.md)、[ORBIT MAN](orbit-man-flash/README.md)、[ORBIT MAN](orbit-man/README.md)、[OUTPOST PATROL](outpost-patrol/README.md)、[OVER EXPLODE](over-explode/README.md)、[OVERTURN](overturn/README.md)

**P**：[P FIT](p-fit/README.md)、[p3j2](p3j2/README.md)、[PAINT BALL](paint-ball/README.md)、[PAIRS DROP](pairs-drop/README.md)、[PAKU PAKU](paku-paku/README.md)、[Palm Adventure](palm-adventure/README.md)、[PARALLAXIA](parallaxia/README.md)、[PARKING](parking/README.md)、[PARSEC47](parsec47/README.md)、[PERISCOPE PING](periscope-ping/README.md)、[PHASERUN](phaserun/README.md)、[PHOTON LINE](photon-line/README.md)、[PILEUP](pileup/README.md)、[PILEUP（agentic-gamedev-games）](pileup-getaway/README.md)、[PILLARS 3D](pillars-3d/README.md)、[PIN CLIMB](pin-climb/README.md)、[PINCER ATTACK](pincer-attack/README.md)、[PingPongDash](pingpongdash/README.md)、[PISTOL360](pistol360/README.md)、[piyopoyon](piyopoyon/README.md)、[PIZZA ARROW](pizza-arrow/README.md)、[PLANET MOON](planet-moon/README.md)、[PLASMA SPLITTER](plasma-splitter/README.md)、[Pod Migration](pod-migration/README.md)、[POKER ASSORTMENT](poker-assortment/README.md)、[POLAR NS](polar-ns/README.md)、[Polarity Lasso Chain](polarity-lasso-chain/README.md)、[POLE SLIP DOWN](pole-slip-down/README.md)、[pongpector](pongpector/README.md)、[PORTAL J](portal-j/README.md)、[PRESS M](press-m/README.md)、[PRESSBOUND](pressbound/README.md)、[PROMINENT MOUNTAIN](prominent-mountain/README.md)、[Prooffall Cascade](prooffall-cascade/README.md)、[propagate](propagate/README.md)、[PSEUDO COLLISION](pseudo-collision/README.md)、[PULSE PIPER](pulse-piper/README.md)、[Pulse Stream](pulse-stream/README.md)、[PUMP CIRCLE](pump-circle/README.md)、[PUMP PRESS](pump-press/README.md)、[PutiPati](putipati/README.md)、[pwing](pwing/README.md)

**Q**：[QUANTUM LEAPER](quantum-leaper/README.md)

**R**：[R RING](r-ring/README.md)、[R WHEEL](r-wheel/README.md)、[RAID](raid/README.md)、[RB DRIVE](rb-drive/README.md)、[Re: W32/Badtrance](re-w32-badtrance/README.md)、[REBIRTH](rebirth/README.md)、[REFBALS](refbals/README.md)、[REFLECRED](reflecred/README.md)、[REFLECTOR](reflector/README.md)、[REFLECTOR SATELLITES](reflector-satellites/README.md)、[REFREV](refrev/README.md)、[REGENE](regene/README.md)、[REV GRAV](rev-grav/README.md)、[REVOLVE A](revolve-a/README.md)、[rgrid](rgrid/README.md)、[RICOCHET PINS](ricochet-pins/README.md)、[RING BLAST](ring-blast/README.md)、[RING WALK](ring-walk/README.md)、[ROBOT SWARM](robot-swarm/README.md)、[Rocket Trail](rocket-trail/README.md)、[ROLFRG](rolfrg/README.md)、[ROLL HOLD](roll-hold/README.md)、[ROLL S](roll-s/README.md)、[ROLLNROPE](rollnrope/README.md)、[ROPES](ropes/README.md)、[ROTATING TUNNEL](rotating-tunnel/README.md)、[ROTATION ROD](rotation-rod/README.md)、[ROW LEFT RIGHT](row-left-right/README.md)、[rowcov](rowcov/README.md)、[RPS](rps/README.md)、[rRootage](rrootage/README.md)

**S**：[S LANES](s-lanes/README.md)、[S SHAKE](s-shake/README.md)、[Saeki](saeki/README.md)、[sample-deep-diver](sample-deep-diver/README.md)、[SATELLITE CATCH](satellite-catch/README.md)、[SCAFFOLD](scaffold/README.md)、[SCAFFOLD NOW](scaffold-now/README.md)、[SCRAMBIRD](scrambird/README.md)、[SCREEN](screen/README.md)、[SEA VS ISLAND](sea-vs-island/README.md)、[Sensya](sensya/README.md)、[SHEEP RUNNING](sheep-running/README.md)、[SHINY](shiny/README.md)、[SIDE SHOT BOOSTER](side-shot-booster/README.md)、[SIDE TO SIDE](side-to-side/README.md)、[SIDE WALLS MULTI KICKS](side-walls-multi-kicks/README.md)、[SIGHT ON](sight-on/README.md)、[SIN CAR](sin-car/README.md)、[SINE CIRCUS](sine-circus/README.md)、[sinebomb](sinebomb/README.md)、[SKI GAME](ski-game/README.md)、[SKI ZONE](ski-zone/README.md)、[SKY FLOOR](sky-floor/README.md)、[SKY GOLF](sky-golf/README.md)、[SKY RAFTSMAN](sky-raftsman/README.md)、[SKYHAUL](skyhaul/README.md)、[SLALOM](slalom/README.md)、[SLASHES](slashes/README.md)、[SLICK SLACK](slick-slack/README.md)、[SLIME STRETCHER](slime-stretcher/README.md)、[SMILY ANGRY](smily-angry/README.md)、[SMOKE G](smoke-g/README.md)、[SNAKE 1](snake-1/README.md)、[SNAKE SHIFT](snake-shift/README.md)、[SNAKY](snaky/README.md)、[snowdrop](snowdrop/README.md)、[soniper](soniper/README.md)、[SOROBAN FREAKS](soroban-freaks/README.md)、[sort-war](sort-war/README.md)、[SPACE SHIPS CONTACT ACCIDENTAL](space-ships-contact-accidental/README.md)、[SPEARAIN](spearain/README.md)、[Speed Barricade](speed-barricade/README.md)、[SPEED BARRIER](speed-barrier/README.md)、[SPIKE SIDE](spike-side/README.md)、[SPIKE TUBES](spike-tubes/README.md)、[SPLASH BUBBLE](splash-bubble/README.md)、[SPLITZIG](splitzig/README.md)、[springcar](springcar/README.md)、[SPRINGING](springing/README.md)、[SPRINGING TREE](springing-tree/README.md)、[SQUARE BAR](square-bar/README.md)、[SQUARE RAILS](square-rails/README.md)、[STAGE SEPARATION](stage-separation/README.md)、[STAR EATER](star-eater/README.md)、[STOMPING BUBBLES](stomping-bubbles/README.md)、[STOMPSHELTER](stompshelter/README.md)、[STORMVEIL](stormveil/README.md)、[STRONG BUY STRONG SELL](strong-buy-strong-sell/README.md)、[SUB JUMP](sub-jump/README.md)、[SUM TEN](sum-ten/README.md)、[SUM10](sum10/README.md)、[SUNFLOWER SWAY](sunflower-sway/README.md)、[SUPER SPEED SNAKE CHASES CURSOR](super-speed-snake-chases-cursor/README.md)、[SURVIVOR](survivor/README.md)、[Suzuri](suzuri/README.md)、[SWINGBY](swingby/README.md)、[SWITCHBOARD](switchboard/README.md)

**T**：[T HANOI](t-hanoi/README.md)、[T LANES](t-lanes/README.md)、[T LASER](t-laser/README.md)、[T PUNCH](t-punch/README.md)、[TANK FIRES BLOCK](tank-fires-block/README.md)、[TAPE J](tape-j/README.md)、[TAPPUMP](tappump/README.md)、[TARUTOBI](tarutobi/README.md)、[TEETER](teeter/README.md)、[The Kibasen](the-kibasen/README.md)、[The River Meguro](the-river-meguro/README.md)、[thread](thread/README.md)、[THROW M](throw-m/README.md)、[THRUST CAVE](thrust-cave/README.md)、[THRUST LR](thrust-lr/README.md)、[THRUST STRAFE](thrust-strafe/README.md)、[THUNDER](thunder/README.md)、[TILTED](tilted/README.md)、[TIMBER TEST](timber-test/README.md)、[timebomb](timebomb/README.md)、[Titanion](titanion/README.md)、[TOBITARO](tobitaro/README.md)、[TOBURIED](toburied/README.md)、[TONGUE HUNTER](tongue-hunter/README.md)、[TOP EDGE SCROLL](top-edge-scroll/README.md)、[TORNADO TWISTER](tornado-twister/README.md)、[Torus Trooper](torus-trooper/README.md)、[TOSSED HUMANS SPLIT OVER](tossed-humans-split-over/README.md)、[TOTOGE](totoge/README.md)、[TOWER TOP](tower-top/README.md)、[TR BEAM](tr-beam/README.md)、[TRIPLE TRAPLE](triple-traple/README.md)、[TROJAN DEFENSE](trojan-defense/README.md)、[TT FENCE](tt-fence/README.md)、[TUMIKI Fighters](tumiki-fighters/README.md)、[TURBO TUNNEL](turbo-tunnel/README.md)、[TURBULENT](turbulent/README.md)、[TURTLE TIDE](turtle-tide/README.md)、[TWHOLS](twhols/README.md)、[TWIN JUMPERS](twin-jumpers/README.md)、[TWIN P](twin-p/README.md)、[TWIN ROCKETS](twin-rockets/README.md)、[TWIN VECTOR](twin-vector/README.md)、[TWO FACED](two-faced/README.md)、[TWO LANE](two-lane/README.md)、[TYPHOON AVENUE](typhoon-avenue/README.md)、[typingcommand](typingcommand/README.md)

**U**：[UD CAVE](ud-cave/README.md)、[ufast](ufast/README.md)、[ULTRA SUPER REFLECTION GUIDE](ultra-super-reflection-guide/README.md)、[UNCTRL](unctrl/README.md)、[undermine](undermine/README.md)、[UNDERTOW](undertow/README.md)、[UP 1 WAY](up-1-way/README.md)、[UP DOWN PRESS](up-down-press/README.md)、[UP SHOT](up-shot/README.md)、[Urban Drivin'](urban-drivin/README.md)

**V**：[V BOMB](v-bomb/README.md)、[vader](vader/README.md)、[vault](vault/README.md)、[VH WALLS](vh-walls/README.md)、[VINE CLIMBER](vine-climber/README.md)、[VISITAN](visitan/README.md)、[VOLT KEEPER](volt-keeper/README.md)

**W**：[WallAll](wallall/README.md)、[Warp Chase Holdline](warp-chase-holdline/README.md)、[WASD THRUST](wasd-thrust/README.md)、[WAVY BIRD](wavy-bird/README.md)、[WIND POWER](wind-power/README.md)、[WIND RANG](wind-rang/README.md)、[WINDOW WASHER](window-washer/README.md)、[WIPE BLADE](wipe-blade/README.md)、[WIPER](wiper/README.md)、[Wok](wok/README.md)、[WRECKFALL](wreckfall/README.md)

**X**：[XRD](xrd/README.md)

**Y**：[YOU HAVE ONE SHOT](you-have-one-shot/README.md)

**Z**：[ZARTAN](zartan/README.md)、[ZIG SABER](zig-saber/README.md)、[Zig-Zag Pressure](zigzagpressure/README.md)、[ZIP FALL](zip-fall/README.md)、[ZONE B](zone-b/README.md)、[ZOOM IO](zoom-io/README.md)、[zyoukuu](zyoukuu/README.md)

**その他**：[業平 / Narihira](narihira/README.md)
