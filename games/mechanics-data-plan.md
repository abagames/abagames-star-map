---
title: "ゲームメカニクスデータ拡充方針"
type: game
tags: [game, game-design, workflow]
sources: []
status: draft
updated: 2026-11-05
---

# ゲームメカニクスデータ拡充方針

2026-10-07に著者が提示した調査プロンプトと、そのレビューをまとめた設計案。既存ゲームのメカニクスを確認した記録ではない。著者案の調査原則と17項目を維持し、以下の参照・不明値・版管理はエージェントからの修正提案として記録する。当初は実装・語彙の確定・個別調査が未着手だった。2026-10-07の実施依頼により、[初期試行結果](../docs/history/mechanics-pilot.md)と[記録基盤](mechanics/README.md)を実装した。以下の0.1-draft案と架空例は提案時の記録として維持する。

## 目的と既存データとの分担

一次資料から入力、行動、状態変化、オブジェクト関係、資源変換、得点、進行、終了条件を抽出し、多数のゲームを比較できるようにする。感想、紹介記事、歴史的重要性の評価を目的にしない。

- [ゲーム一覧CSV](../sources/abagames_games.csv)：タイトル、分類、リンク、画像、表示順の既存情報を維持する。
- [年代台帳](chronology.md)：公開・改訂・推定年代とその根拠を維持する。メカニクス調査から年代を無断で上書きしない。
- メカニクスJSON：別ファイルでゲームとルールの構造を記録する。CSVへ多数の列を追加しない。
- [ビューア拡張案](../docs/history/atlas-plan-and-trials.md#aba-games-atlas-ビューア拡張案)：上記データから作る表示・探索の仕様。調査データはこのビューア以外の将来の問い合わせにも利用できる。

JSONの保存先は `games/mechanics/<game_id>/<variant_id>.json` を候補とする。これは提案段階の保留だった。2026-10-07の実施依頼でこの保存先を採用した。生の取得資料と、手で検証した構造化データを分離し、後者を一括再生成で上書きしない。

## 第1段階の優先順位と完了条件 — 2026-10-07改訂

初期試行後、著者は「少なくとも全ゲームに対して1段階の調査を行うまでは」全敵・全stageの調査は不要と述べ、その方針とAtlas初期版の必要情報を揃える改訂を指示した（2026-10-07）。**既存試行の記録欠落を補修した後、全ゲームの第1段階調査を優先する。全敵・全stage・全弾幕の網羅は第1段階の完了条件にしない。**

対象母集団は現在のカタログのゲームと、KBですでに把握したカタログ外のゲーム。カタログのツール・コレクションと個々のゲームを区別し、既知の漏れを対象から消さない。調査開始時に対象一覧とその版を固定し、新たに見つかったゲームは追加履歴を残す。「全ゲーム」はこの明示した対象集合についての到達状況であり、未知の作品まで網羅したという意味ではない。

第1段階は各ゲームの主要な操作・報酬・危険・進行の仕組みを同じ基準で記録する。各作品について着手、必要項目確認済み、必要項目に不足あり、資料取得不能、対象外を区別し、不足と停止理由を残す。全対象を一巡したことと、全variantがAtlas配置可能なことは別に集計する。確認できない作品だけを深掘りし続けて他作品への着手を止めない。

### 再開時の調査優先順位 — 2026-10-09

著者は既存goalの再開に際し、全作品の共通15 slotと根拠の収集・確認を優先し、未分類の主要状態・役割・関係と記録不足を解消するよう指示した。初期比較に不要な詳細数値・式・稀な例外、全敵・全stageの網羅は後回しにする。既存の詳細記録は保存する。

追加確認は必要slotの疑問を解く範囲へ限定する。詳細例外の未実行だけを新たな配置条件にせず、主要分類や重要な効果が不足する場合は不足として残す。資料不足は不明と記録し、全対象一巡と必要項目確認完了を別集計にする。既存の詳細調査を削除・確認済みへ読み替える変更ではない。

### 全ゲームに共通の調査範囲

対象版・modeを固定し、次の機能を主要ルールの範囲とする。

- プレイヤーまたは操作対象の、ゲーム進行中の機能的な入力と行動。同義キー・方向・速度量の違いで分割しない。自動移動・自動攻撃・付着武器等、操作対象の側で入力なしに行う機能も含む。敵AIの全行動、表示・音・メニュー操作は行動数の対象外。
- それらの行動が接続する対象の機能型、主要な報酬・被害・防御・回収・生成・付着等の相互作用、成立条件、効果、重要な処理順。特殊な敵名ごとに全処理を調べず、主要な機能型を用いる。
- 操作対象の能力・行動・報酬・危険を左右する状態と資源、およびその変換、同一個体の役割変更、継続する物体関係。
- 通常の操作領域の空間・時間、ルール上の残留物、主要な得点・修飾、段階進行・難易度変化、life/stage/run等の終了と終了しない損失。

実質的なルール差のあるmodeはvariantに分ける。全stageの出現表、全敵の数値・弾幕、乱数分布、希少な例外、全体の最適戦略は後段へ残す。別stageに主要構造を変えるルールがあると公式説明等から分かった場合は、その違いだけを追加確認し、全stageの網羅へ広げない。基本ルール自体が不明な場合の追加調査・実行確認も、その疑問を解く範囲に限定する。

### 第1段階・Atlas共通チェック表

初期比較profileを `stage1-core-sets-v1` とする。以下の必要slotはすべて上記の共通範囲に限定する。各slotについて採用するレコードID/JSON Pointer、確認範囲、claim ID、確認状態をチェック表へ残し、Atlasのfeature manifestへ引き継ぐ。作品ごとに確認できた項目だけを必要slotとして選び直さない。

| カテゴリ | 第1段階で確認する必要slot | 初期距離に入れない詳細 |
| --- | --- | --- |
| Input | ゲーム進行中の機能的mapping一覧、参照signal.category・temporal_mode・action.category。入力なしならその根拠。 | 同義キーの全列挙、物理deviceの違い、メニュー操作。 |
| Actions | 範囲内の機能的action一覧、category・continuous・automatic、重要な条件と直接効果。 | 敵AIの全動作、量・座標の厳密な一致。 |
| Interactions | 主要相互作用のactor/targetのrolesまたはstate.category、trigger.category、effect.operationと対象、継続関係の向き。 | 全敵・全弾幕の例外、条件式の意味同値判定。 |
| Role transitions | 主要対象の同一instanceのremove_roles→add_roles。別instance生成とは分ける。不存在なら範囲と根拠。 | 全敵型の変身一覧。 |
| Resource conversion | 能力・報酬・危険に関わる主要state.category、確認した変換の入力/出力categoryまたはrolesと消費有無。変換の不存在も根拠付きで記録。 | 全内部変数、初期値・上下限の網羅、数量、可逆性の網羅。 |
| Space/Time | gameplay_dimensions、境界と適用対象、connectivity、scrolling、camera、主要残留物のkind/scope、時間進行・入力依存、主要な時間操作category/usageとtiming category。 | 全stage配置、実秒・cooldown量、演出だけの残留物。 |
| Scoring | 主要得点trigger.category→score、主要modifier.category。得点なしなら根拠付き適用不能。 | score_survival_relation、全敵の点数、全体戦略。 |
| Progression | 主要structure・advancement.category・difficulty.direction/対象category、主要termination.scope/outcome/categoryと終了しない損失。 | 全stage順・出現表、全boss/timeout例外、詳細難易度式。 |

必要slotは確認済みの有無を判定する。集合が存在するときは共通範囲内の機能型を列挙し、確認した一例を全体として扱わない。主要状態の分類がpendingなら該当slotを不足扱いにし、確認済み部分だけで完全profileとしない。詳細用に記録した範囲外の値は距離やAxesへ自動加算しない。

重要な効果は説明文だけに残さずeffects・state・typed referenceへ接続する。例えば移動が確認済みなのにmove.effectsが空なら記録欠落として補修する。「第1段階の範囲外なので未調査」と「範囲内で確認した結果ない」を区別し、後者に限って既知の空集合を使う。

第1段階の必要項目確認済みは、チェック表の全slotについて根拠付きの確認または適用不能判定があり、参照検査と原資料との第二読を終えた状態。KBページのdraft→doneや全ルールの調査完了を意味しない。Atlas初期距離はexplicit claimだけを採用するため、調査範囲を一巡しても推定・不明・未分類が残るvariantは未配置にできる。

### 停止、費用、深掘り

次作品へ移る前に、調べた資料、残る不足、追加で何を調べれば解けるか、停止理由を記録する。取得、第一読、構造化、第二読、必要な実行確認の時間を分けて記録し、基盤整備の時間と混ぜない。先の試行には工程別時間計測がないため、全作費用の実測値として転用しない。

全対象の第1段階を一巡するまでは、全敵・全stageの網羅調査をキューの前提にしない。一巡後も一律の深掘りは必須ではなく、具体的な比較・検討で必要になった作品と領域を調べる。第1段階で不足する主要ルールの追加確認は、網羅調査とは別の作業として扱う。

## 調査対象と識別

各調査でタイトル、既知URL・リポジトリ、platform、版、mode/ruleset、対象コミットを固定する。

`game_id` は作品の恒久識別子、`variant_id` は版・ルールの識別子、`catalog_work_ids` は既存カタログへの対応とする。既存のタイトル・URL由来の識別子を、そのまま恒久的な作品IDとみなさない。複数の公開先と移植版の同一性は根拠を確認し、不明な場合は保留する。

入力の意味、衝突結果、得点、オブジェクト関係、資源変換、終了条件、能力、リスク構造が変わるmode/版は別variantにする。初期はvariantごとの完全なレコードを用い、複雑な継承・差分形式は導入しない。共通内容の根拠は共有できる。

## 調査手順

1. カタログ、個別ページ、関連する原則、ライブラリ、執筆資料を横断検索する。既存ページの `draft` を確認済み事実として転記しない。
2. コード、公式README・マニュアル・配布ページ、プレイ、作者解説、二次資料を確認する。コードを優先するが、未使用処理・版違い・実装と説明の不一致を保存する。
3. リポジトリはコミットとファイル位置、配布物は版とハッシュ、ページはURLと取得日、プレイは使用版・手順・観察記録を保存する。
4. 確認したルールを構造化し、すべての重要な記述を根拠へ接続する。二次資料だけで確定せず、不明事項を補完しない。
5. 正規化語彙へ対応付ける。固有名は `original_name` 等で保存するが、比較用分類へ混入させない。
6. 参照と根拠を検査し、原資料との第二読を行う。未調査・不一致・費用のため見送った事項を明記する。
7. JSONとは別に100〜200字で、特徴的な因果構造、比較に有効な特徴、残る不確実性だけを要約する。

取得は既存のローカル資料・キャッシュを優先する。外部取得は必要な資料に限定し、キャッシュして再取得を避ける。調査範囲と停止理由を記録し、全作品の網羅取得を初期段階の条件にしない。

## 記録する17項目

| 項目 | 記録内容・注意 |
| --- | --- |
| game | タイトル、作者、platform、実装、作品ID、variant。年代は台帳参照と根拠付きの表示値を分ける。 |
| input | 物理デバイス、信号、入力→action、時間的意味。mappingに入力元のIDも付ける。 |
| actions | action ID、汎用カテゴリ、継続性、自動性、条件。自動行動とプレイヤーが直接行う行動を区別する。 |
| entities | entity ID、原名、機能的roles。外見ではなく役割を記録する。 |
| role_transitions | 同一オブジェクトの役割の追加・除去。破壊後の別オブジェクト生成とは区別する。 |
| interactions | actor、target、発生条件、効果、例外。同時に付着・所有・包含等の関係も記録可能にする。 |
| state_variables | 型、単位、scope、初期値、上下限、機能。未知の数値は補完しない。 |
| conversions | 入出力、量、消費の有無、条件、可逆性。単なる同時変化や必要条件を変換とみなさない。 |
| causal_relations | 原則として increases / decreases / enables / disables / converts_to / triggers / requires / risks。sourceとtargetをID参照する。 |
| space | ゲーム内次元、描画方式、境界・接続、スクロール、camera、残留物とその持続範囲を分離する。 |
| time | 時間進行、入力依存、操作可能な時間変化、タイミング条件。realtimeとinput_drivenを排他的にしない。 |
| progression | 段階構造、進行条件、難易度変化。得点や終了と分ける。 |
| termination | life / round / stage / run等のscope、成功・失敗、条件、終了しないペナルティ。 |
| scoring | 得点イベント、修飾条件、式や量、生存との関係。局所的なルール上の競合と、実証された戦略上のトレードオフを分ける。 |
| hardware_affordances | ハード固有の性質をルールに利用している場合のみ。単なる対応機種を入れない。 |
| derived_patterns | 上記構造から導いた解釈、basis、推定理由。一次観察と区別する。 |
| evidence | 各claimと出典・位置・確認状態を結ぶ。下記の接続規則を使う。 |

## 根拠と不明値の仕様案

ルール、interaction、conversion、causal relationなどにローカルIDを付け、`evidence_ids` でclaimへ接続する。claimは対象のJSON Pointerを持つ。出典は別の `sources` にまとめ、ひとつのclaimが複数資料を参照できるようにする。

claimの状態は `explicit` / `inferred` / `uncertain`。`inferred` は推定理由必須。これは全項目で使え、derived_patternsだけに限定しない。資料間の矛盾は片方を消さず記録する。

値が得られていない場合は型に合わせて `null` とする。数値・真偽値へ文字列 `unknown` を入れない。項目の調査状態は別に `confirmed` / `unknown` / `not_investigated` / `not_applicable` / `partial` を持つ。空配列・falseだけで未調査を表さない。「確認した結果ない」なら `confirmed` と空配列等を組み合わせる。

confidenceの0〜1値は判定基準が未定のため初期版では任意とする。出典種別・確認状態・推定理由を優先し、未較正の数値を確率として扱わない。

根拠の接続、セクション構造、参照の具体例は末尾の「架空ゲームの完全な記録例」を参照する。提案時点ではJSON Schemaと機械validatorは未実装だった。実施版0.1は[記録guide](mechanics/README.md)を参照する。


## フィールド型と初期値リスト（0.1-draft）

以下は調査に使う初期仕様案。固定列挙も語彙も、変更時には版を更新する。「固定」は調査者がその場で追加しないという意味。「拡張語彙」は既存値を優先し、収まらない場合に候補として提案できるという意味である。

### 共通規則

- 17セクションは常に存在させる。各セクションの `coverage` は `confirmed` / `unknown` / `not_investigated` / `not_applicable` / `partial`（固定）。`partial` は一部のみ確認済みで、未調査の範囲を `gaps` に書く。
- 単純な配列セクションは `actions` / `entities` / `role_transitions` / `state_variables` / `conversions` / `causal_relations` / `hardware_affordances` / `derived_patterns` / `evidence`。形式は `{ "coverage": "...", "items": [], "gaps": [], "evidence_ids": [] }`。
- 複合セクションは `game` / `input` / `interactions` / `space` / `time` / `progression` / `termination` / `scoring`。形式は `{ "coverage": "...", "data": {}, "gaps": [], "evidence_ids": [] }`。以降のフィールドはこのdata内に置く。interactions.dataは `items` と `object_relationships`、input.dataは `devices` / `signals` / `mappings` を持つ。
- coverageは対象全体の状態。混在する部分の状態は `field_coverage` にdata/items内の相対JSON Pointerと状態を対応付ける。例えば `{"/modifiers": "confirmed", "/score_survival_relation": "unknown"}`。部分値の根拠はclaim.targetsで対応付ける。
- `confirmed` は記録対象の範囲を確認した状態であり、すべてのclaimが `explicit` であることを意味しない。不存在を表す空配列には、その調査範囲と根拠を記録する。
- 各記録の `id` はvariant内で一意の文字列。参照は `entity:<id>` / `action:<id>` / `state:<id>` / `interaction:<id>` / `conversion:<id>` / `relation:<id>` / `event:<id>` / `rule:<id>` / `device:<id>` / `signal:<id>` / `mapping:<id>` / `role_transition:<id>` / `object_relationship:<id>` / `modifier:<id>` / `pattern:<id>` / `control:<id>` / `random_process:<id>` とし、実際に存在する対象だけを参照する。
- 参照の対応先はentity→entities.items、action→actions.items、state→state_variables.items、interaction→interactions.data.items、conversion→conversions.items、relation→causal_relations.items、event→scoring.data.events。rule→progression.data.advancement_conditions / difficulty_changes、termination.data.conditionsのid。device/signal/mapping→input.dataの対応配列、role_transition→role_transitions.items、object_relationship→interactions.data.object_relationships、modifier→scoring.data.modifiers、pattern→derived_patterns.items、control→game.data.control.controllers、random_process→progression.data.random_processes。rule IDも複数配列を通じて重複させない。
- 同じ現象の詳述と要約は `describes`（型付き参照配列）で対応付ける。別レコードでも、意味のある相違がなければ独立した特徴として加算しない。参照の存在と参照型の整合性を検査する。
- `evidence_ids` はclaim IDの文字列配列。重要な記述に必須。メタデータにもJSON Pointerを使ってclaimを対応付ける。固有名・注記以外の比較対象値を自由文だけにしない。
- 不明なスカラーは `null`、不明な集合全体も `null`。`[]` は既知の空集合。部分的に分かった集合は既知の要素と `partial`・gapsを使う。falseは確認した否定にだけ使う。
- 自由文の `notes`、`gaps`、条件説明、推定理由は文字列または文字列配列。未調査・取得不能・費用のため見送りを区別する。
- 拡張語彙に収まらない項目は分類値を `null` とし、`classification_status: "pending"`、`proposed_value`、理由を保存する。分類済みなら `classification_status: "assigned"`。unknownと未採用語を混同しない。
- トップレベルに `schema_version`、`vocabulary_version`、`game_id`、`variant_id`（文字列必須）、`catalog_work_ids`（文字列配列）、`surveyed_at`（ISO日付）、対象範囲の `survey_scope`（下記のオブジェクト）、`sources`、`record_kind`（固定値 `researched` / `synthetic_example`）を持つ。

### 1. game

`title` は文字列必須、`author` は文字列またはnull。`platforms` と `implementation` は文字列配列またはnull。platformは既存の実機・OS名、implementationは言語・engine/library名を保存するメタデータで、メカニクス分類語ではない。

`version`、`mode`、`ruleset` は文字列またはnull。対象版が不明でも `variant_id` と調査範囲は必須。不明な版を確定版と併合しない。`variants` は同一gameに属するvariant IDの参照配列であり、別variantのルールをこの欄に混ぜない。

`chronology_refs` は台帳のレコードを特定する参照配列（work ID、出典・日付等の照合キー）。台帳の行番号だけを恒久参照にしない。表示用 `year` は整数またはnull、範囲なら `year_start` / `year_end`。`date_basis` は `release` / `revision` / `provisional`（固定）またはnull。台帳の推定注記と根拠を引き継ぐ。

2026-11-06、著者判断で語彙0.6に、ゲーム全体が持つ仕組み `mechanic_tags` を追加した。`{tag, basis, notes, evidence_ids}` の配列で、tagは著者の2023年のメカニクスタグ（[写し](../sources/mechanic-tags-2023.md)）のうち、自機（player）・武器（weapon）・障害物（obstacle）・規則（rule）の54タグと、場（field）のうち空間・形の16タグ（計70）。意味はそのタグの説明に従う。basisは、著者がその作品に付けたタグなら `author_index_2023`（claimはexplicit、写しを出典にする）、調査者が原資料から判断したものなら `survey`（claimはinferred）。fieldの題材の3タグ（space、water、weather）は、規則を比べる範囲外として含めない（著者判断、2026-11-06）。fieldの空間・形のタグは、`space`欄（`gameplay_dimensions`など）と重なっても別に付ける。`space`欄は記録の読み、タグは著者の分類である。著者のタグがある作品でも、著者が付けていないタグを調査者が加えてよい（basis=survey）。著者のタグが記録の読みと食い違う場合は、記録の読みに従って値を付ける（著者判断、2026-11-06。[見落としの点検](../docs/history/atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし)の12件）。ゲーム単位の著者のタグは消さずに写し、食い違いはclaimのreasoningに書く。

### 2. input

`devices` は `{id, category, original_name}` の配列。category初期語彙は `button` / `dpad` / `keyboard` / `mouse` / `stylus` / `joystick` / `analog_stick` / `touchscreen`。buttonやdpadは入力部品、keyboard等は装置であり、`part_of` でdevice型付き参照を指定して構成を表せる。両方を独立した入力数として数えない。

`signals` は `{id, device_id, category}` の配列。category初期語彙は `press` / `release` / `hold` / `discrete_direction` / `absolute_position` / `relative_motion` / `analog_value` / `path` / `gesture` / `tap_frequency`。pathやfrequency等の集約信号は `derived_from` で元signal型付き参照を指定できる。

2026-11-06、著者判断で語彙0.6に、信号の任意の `key_range` を加えた。値は `whole_keyboard` だけで、押すキーの選び方そのものが操作の内容になる信号に付ける（キーの配置が画面の位置に対応する、文字や数字のキーを打つ）。方向キーや決まった数個のボタンには付けない。categoryは押した瞬間ならpressのまま残す。位置か文字かはsignalのnotesに書く。根拠は、そのキーの使い方を書いた原資料の位置を引くclaim（explicit）。

`mappings` は `{id, signal_ids, action_ids, temporal_mode, conditions, notes, evidence_ids}`。device_id、signal_idsとaction_idsは型付き参照（後二者は配列）で、ひとつの入力が複数行動を起こす場合も保存する。temporal_mode初期語彙は `instantaneous` / `continuous` / `duration_sensitive` / `release_triggered` / `timing_sensitive` / `sequence_sensitive`。複数該当なら配列にし、互いに異なる条件ならmappingを分ける。

### 3. actions

`id`、`category`、`continuous`、`automatic`、`conditions`、`effects`、`notes`、`evidence_ids` を持つ。effectsはinteractionと同形式で、移動量等の直接の結果を記録する。category初期語彙は `move` / `aim` / `attack` / `defend` / `evade` / `capture` / `release` / `transform` / `place` / `manipulate` / `select` / `accelerate` / `rotate` / `attach` / `detach`。

`transform` と `manipulate` の境目（著者判断、2026-11-06）：`transform` は自機や物体の体（付いた腕・舌・紐・線を含む）の大きさ・長さ・形・色・相（実体/すり抜け、形態）を変える操作、`manipulate` はそれ以外の状態（道筋、重力、場のマス、速さ、時間、視点、倍率、進行）を変える操作とする。効果の届く範囲（選択範囲、妨害範囲、探知の輪、ビームの射程、反撃の弧）は体ではないので `manipulate`。形の変化が別の働き（溜め、減速、押し込み）の副産物にすぎない操作は、purposeが示す主な働きに従って `manipulate` のままとする。この境目で22の操作の分類を直した（全てinferred、理由はclaimのreasoning）。

continuousとautomaticはbooleanまたはnull。automaticは毎フレーム実行されるという意味ではなく、当該行動が直接の入力なしに発動するという意味。条件によって変わる場合は条件別の記録にする。

2026-11-06、著者判断で語彙0.6に、操作の目的 `purpose`（任意の配列）を追加した。categoryが動きの種類（動かす、加速する、操作する）を表すのに対し、purposeは何のための操作か（伸ばす、推進する、止まる）を表す。値は著者の2023年のメカニクスタグ（[写し](../sources/mechanic-tags-2023.md)）の操作タグの動詞31語で、意味はそのタグの説明に従う：`adjust_angle` / `attack` / `avoid` / `change_field` / `charge` / `defend` / `defenseless` / `detach` / `erase` / `extend` / `fall` / `flap` / `go_forward` / `inhale` / `jump` / `jump_into_another` / `locate` / `move` / `pierce` / `power_up` / `reverse_state` / `rotate` / `select` / `select_route` / `shoot` / `spawn` / `split` / `stop` / `throw` / `thrust` / `turn`。
- プレイヤーの入力で起きる操作（automatic=false）に付ける。入力をやめると自動で戻る操作（伸びた物が縮む、上がった物が落ちる）が独立した操作として記録されていれば、それにも同じ目的を付ける。戻る処理が自動の移動など別の処理と同じ操作にまとめられている場合は、その操作には付けない（その操作の目的を誤って表すため）。入力と無関係な自動の操作（自動の前進、自動の射撃）には付けない。
- 著者がその作品に操作タグを付けている場合は、そのタグの動詞を対応する操作に付け、claimのstatusはexplicitとし、写しを出典にする。どの操作に対応するかの判断はreasoningに書く。著者のタグがない作品・操作では、調査者が原資料から判断し、statusをinferredとする。
- 著者のタグ（`on got item:`）のうち、アイテムの取得で起きるもの（power up、spawn、reverse state）は、取得の相互作用（interactions）の `purpose` に付ける。
- 31語に当てはまらない操作は付けず、notesに書く。値の追加は著者が判断する。

### 4. entities

`id`、`original_name`（文字列またはnull）、`roles`（分類語配列またはnull）、`notes`、`evidence_ids`。roles初期語彙は `player` / `enemy` / `projectile` / `obstacle` / `collectible` / `weapon` / `terrain` / `attachment` / `hazard` / `resource` / `target`。

entityは機能的な型を表す。rolesはその型が持ち得る役割で、常に全役割が同時に有効とは限らない。条件付きの変化はrole_transitionsへ記録する。

### 5. role_transitions

`id`、`entity`（entity参照）、`remove_roles`、`add_roles`（roles語彙の配列）、`trigger`、`conditions`、`evidence_ids`。単一のfrom/toではなく役割の追加・除去で表す。

triggerは後述のtriggerオブジェクト。同一instanceの変化か不明ならclaimをuncertainにし、破壊後に別instanceがspawnする処理を同一個体の変身として確定しない。

### 6. interactions とオブジェクト関係

`id`、`actor`、`target`（entity参照またはnull）、`trigger`、`conditions`、`effects`、`notes`、`evidence_ids`。

triggerは `{category, refs, description}`。category初期語彙は `collision` / `proximity` / `alignment` / `attack` / `timeout` / `input` / `destruction` / `collection` / `state_threshold`。語彙0.4で `periodic` を追加した（著者判断、2026-11-05）。periodicは、update（または一定のupdate数・一定のscroll量）が来ること自体をきっかけに、続いている状態（生存・距離・速さ・大きさ・乗っている・保持している等）に応じて繰り返し加点・置き直し・減点するもの（例：毎frameの生存点、scroll量に比例する加点、30 tickごとに大きさの点）。timeoutは、時間切れ・制限時間の満了・精算と、時計で起きる世界側の出来事（一定間隔の投球、遅れて起きる爆発、演出の終了など）に使う。接近・接触・入力が原因で毎frame加点されるもの（かすり点など）は、原因の分類（proximity等）のままとする。periodicは得点のきっかけに使う。得点以外で毎updateに行う継続処理（スクロールで物を動かす、毎update難度を上げる等）はきっかけを持たないものとし、trigger.categoryをnullにする。timeoutは時間切れ・期限に限る（著者判断、2026-11-05）。refsはentity/action/state/event等への参照配列。世界全体のイベント等でactorが適用不能ならnullとし、理由を明記する。時計・進行で起きる世界側の処理（trigger.categoryがtimeout・periodic・state_threshold、またはきっかけを持たない継続処理のnull）では、actorがnullであることの理由はtriggerの分類で足り、行ごとのnotesは要らない。効果がentity 1つだけに作用するなら、targetをそのentityにする（著者判断、2026-11-05）。入力・接触・破壊などのtriggerでnullにする場合は、引き続き理由をnotesに書く。

conditionsは `{refs, expression, description}` の配列。expressionは確認した式の文字列またはnullであり、実行するコードではない。適用範囲・例外・処理順序が重要ならdescriptionに残す。条件が確認できていない場合は配列をnullにする。

effectsは `{operation, target, value, expression, notes}` の配列。operation初期語彙は `destroy` / `damage` / `move` / `spawn` / `transform` / `attach` / `detach` / `reflect` / `absorb` / `modify_state` / `score` / `consume_resource`。targetは型付き参照。valueは確認した数値・文字列・booleanまたはnull、expressionは確認した式またはnull。operationに応じて意味と単位をnotesに記録する。

同じセクションの `object_relationships` は `{id, subject, relation, object, conditions, evidence_ids}` の配列。subject/objectはentity参照。relation初期語彙は `attached_to` / `owned_by` / `contains` / `targets`。継続して成立する関係と、それを開始するinteractionを分ける。

### 7. state_variables

`id`、`original_name`、`category`、`scope`、`owner`、`value_type`、`unit`、`initial`、`bounded`、`minimum`、`maximum`、`functions`、`evidence_ids`。

category初期語彙は `health` / `time` / `energy` / `score` / `multiplier` / `charge` / `inventory` / `body_size` / `speed` / `visibility` / `difficulty` / `position`。scope固定値は `entity` / `world` / `session`。元案のplayer/enemyはscopeではなくownerのentity参照とrolesで表す。

2026-10-09の調査中改訂で語彙0.2に `orientation` / `mode` / `level` / `configuration` を追加した。schema_versionは0.1のまま。角度・射出方向等はorientation、能力/処理分岐を切り替える機能状態はmode、world/step等の進行段階はlevel、色・属性・順序配置等の照合内容はconfigurationとする。数量/消費する保持物はinventory、時間はtime、難易度係数はdifficultyを維持し、level番号を無条件にdifficultyとみなさない。姿勢変化だけから役変更を作らない。

2026-11-05、著者判断で語彙0.5のstate分類に `distance` を追加した。スクロール量・移動量で減っていき、0を下回ると出現・解禁などが起きる残り距離（次の出現まで、曲がれるまで、起爆できるまで等）に使い（数え上げて閾値で起きる同じ形も含む）、難度変化のdirectionはその長さの向きとする。時間で数える待ちはtime、物どうしの距離・長さ・範囲は従来どおりposition・body_size・configuration等とする。

2026-10-20、著者判断で語彙0.3を追加した。既存の語彙に当てはまらず保留していた分類のための追加で、役に `source`（物・資源を生み出す/近くへ供給する）/ `force_field`（範囲内へ力を及ぼす）/ `shield`（他への攻撃を遮る）/ `breaker`（壁・地形を壊す）、関係に `linked_to`（参照・距離・ばね等で結ばれ一方の処理が他方に及ぶ）/ `follows`（他の物の過去の位置・軌跡をたどる）、state分類に `force`（加わる力）/ `load`（溜まって上限で行動を縛る負荷・熱）、得点修飾に `visibility`、value_typeに `sequence`（順序付きの列）を加えた。定義は[語彙表](mechanics/vocabulary.json)のchangesに保存する。追加値は0.3を宣言した記録でだけ使え、検査が版を確かめる。

旧分類の対応はidentity、新4分類は追加であり、旧pendingを一括置換しない。[語彙表](mechanics/vocabulary.json)に版別state一覧と対応表を保持し、検査は記録が宣言した版で使えない分類を拒否する。原資料で対応を確認した記録だけ語彙0.2へ移行し、claim/採用Pointer/レビューhashを更新する。初期profileの必要15 slotを減らした改訂ではない。

value_type固定値は `integer` / `number` / `boolean` / `enum` / `set` / `vector`（語彙0.3で `sequence` を追加）。sequenceは順序に意味のある列で、domain.element_typeに要素の型（`integer` / `number` / `boolean` / `enum` / `vector`、vectorならcomponentsも）を持ち、initialは配列とする。順序を持たないsetとは区別する。`domain` は `{allowed_values, element_type, components}`。enumはallowed_valuesにJSONスカラー配列、setはelement_type（同じvalue_type語彙、入れ子のset/vectorは初期対象外）と必要ならallowed_values、vectorはcomponentsに `{name, value_type, unit, minimum, maximum}` の配列を持つ。適用不能な属性は省略する。initialのenum値はallowed_values内、setは重複なし配列、vectorは成分名をキーとするオブジェクトとし、不明な成分はnullにする。unitは文字列またはnull、initialは型に合うJSON値またはnull。boundedはbooleanまたはnull。minimum/maximumは数値またはnullで、上下限の片側だけ分かる場合も保存する。非数値型の範囲は別途許容値で表す。

functionsは `{refs, description}` の配列。状態の利用先を参照する。状態の存在だけから、その用途を推測しない。

### 8. conversions

`id`、`inputs`、`outputs`、`trigger`、`conditions`、`reversible`、`evidence_ids`。inputs/outputsは `{ref, quantity, expression, consumed}` の配列。refはstate/entity参照、quantityは数値またはnull、expressionは式またはnull。consumedは入力側のみbooleanまたはnull。outputsは生成・増加するものを記録する。

reversibleはbooleanまたはnull。逆変換が確認できる場合は `reverse_conversion_id` で参照する。必要条件でしかない資源は、消費を伴う変換と混同せずconditionsまたはcausal_relationsへ記録する。

### 9. causal_relations

`id`、`source`、`relation`、`target`、`conditions`、`evidence_ids`。source/targetは型付き参照。relation初期語彙は `increases` / `decreases` / `enables` / `disables` / `converts_to` / `triggers` / `requires` / `risks`。

方向はsourceからtarget。`A requires B` はAをsource、Bをtargetとし、B→Aのenablesと混同しない。`risks` はsourceがtargetの不利益を生じ得る条件を記録し、単なる研究者の危険そうという感想を入れない。同じ現象をconversion等と併記する際は `describes` で元レコードを参照し、独立した根拠・特徴として二重計上しない。

### 10. space

- `gameplay_dimensions`：固定値 `0d` / `1d` / `2d` / `3d` またはnull。0dは位置関係がルールに関与しない場合。
- `rendering`：拡張語彙 `text` / `2d` / `pseudo3d` / `3d`。ゲーム内自由度と分離する。
- `boundaries`：拡張語彙配列 `bounded` / `unbounded` / `wrap`。適用されるaxis・領域を付記する。
- `connectivity`：拡張語彙配列 `linear` / `circular` / `grid` / `network` / `continuous`。同時該当を許す。
- `scrolling`：拡張語彙 `none` / `player_driven` / `forced` / `mixed`。
- `camera`：拡張語彙 `fixed` / `player_follow` / `forced_scroll` / `player_controlled` / `mixed`。スクロール条件も記録する。
- `persistence`：`{entity_refs, kind, scope, duration, reset_conditions, evidence_ids}` の配列。kind初期語彙は `movement_trace` / `placed_object` / `destruction_trace` / `terrain_change`、scope固定値は `instant` / `round` / `stage` / `run` / `between_runs`。durationは確認した時間・単位またはnull。

各値は不明ならnull、適用不能は調査状態と理由で表す。例えば3D描画だけからgameplay_dimensionsを3dとしない。

### 11. time

`progression` 固定値は `realtime` / `turn_based` / `hybrid`、不明ならnull。`input_dependency` は拡張語彙 `independent` / `action_advances` / `input_modulates` / `mixed`。時間進行と入力の関係を別軸にする。

`manipulation` は `{category, initiator, conditions, scope, evidence_ids}` の配列。category初期語彙は `pause` / `slow` / `accelerate` / `reverse`。initiator固定値は `player` / `system`。単なるpauseメニューとルール上の時間操作を `usage: menu / mechanic`（固定）とnotesで区別する。

`timing_dependencies` は `{category, refs, window, description, evidence_ids}` の配列。category初期語彙は `duration` / `release_timing` / `reaction_window` / `synchronization` / `sequence` / `frequency`。windowは確認した時間・単位またはnull。`duration` は、時間の長さが規則に効くもの（制限時間・期限、時間で減る報酬、溜めや保持の長さ、無敵や効果の継続時間、受付の窓など）に使い、1 update内の処理順の説明はsequence、発射・生成の待ちのような周期はfrequencyに記録する（著者判断、2026-11-05）。`sequence` は実装の処理順（例：1 update内でstage→field→ship→shotの順に更新する、接触判定が移動より先、など）を表す（著者判断、2026-11-05）。プレイヤーに入力や行動の順番を問う規則はここに入れず、入力のmappingの `temporal_mode: sequence_sensitive` や、行動・相互作用・進行のconditionsへ記録する。

### 12. progression

`structure` は拡張語彙配列 `endless` / `stages` / `levels` / `waves` / `boss_cycles` / `single_objective` / `single_run`。single_runは段階構造のない有限のrunで、成功目標の存在を意味しない。たとえばendlessとwavesは共存できる。

`advancement_conditions` は `{id, category, refs, conditions, scope, evidence_ids}` の配列。category初期語彙は `score` / `survival_time` / `destruction` / `collection` / `distance` / `objective_completion`。scopeは対象段階の名前を記録する。

`difficulty_changes` は `{id, target, direction, trigger, expression, description, evidence_ids}` の配列。targetはstateまたはrule参照、direction固定値は `increase` / `decrease` / `cycle` / `adaptive`。何が変化するか確認できなければ「難しくなる」とだけ確定しない。directionは、targetが指す値の向きとする（難しさの向きではない）。time分類のtarget（待ち時間・出現間隔・効果の継続時間・時間制限）では、それが表す時間の長さの向きとする。速く減らされる残り時間や、速く閾値へ達するcounterは、待ちが短くなるのでdecrease。経過時間そのものを難しさの源として使う場合は、経過時間ではなく、それで変わる値（間隔・数・速さ）をtargetにする（著者判断、2026-10-24）。位置（position分類）に難度を掛けた移動量を足す場合、変わるのは位置の値ではなく1 updateあたりの移動量なので、その移動量を表すspeed分類の算出状態（`<物>-move-rate`、変数として保持されなくてよい）を足してtargetにし、向きはその量の向きとする。難度が値を変えない既存の速度状態はtargetにしない（著者判断、2026-11-05）。

### 13. termination

`conditions` は `{id, scope, outcome, category, conditions, effects, evidence_ids}` の配列。scope固定値は `life` / `round` / `stage` / `run`、outcome固定値は `success` / `failure` / `neutral`。category初期語彙は `resource_depleted` / `collision` / `timeout` / `objective_failure` / `objective_completion` / `stage_clear` / `player_exit`。

条件付きの終了が確認されないscopeは、根拠付き `no_termination_scopes` に列挙する。`none` をイベントのようにconditionsへ混ぜない。`penalties_without_termination` はinteraction/effectを参照する配列で、何を失い、どのscopeが継続するか明記する。life終了とrun終了を同じcollisionとして平均化しない。

### 14. scoring

`events` は `{id, trigger, conditions, effects, evidence_ids}` の配列。得点するstateをeffect.targetで特定し、valueまたは式を保存する。

`modifiers` は `{id, category, refs, conditions, expression, evidence_ids}` の配列。category初期語彙は `proximity` / `speed` / `chain` / `multiplier` / `risk` / `timing` / `accuracy`。

`score_survival_relation` は `{category, scope, basis, explanation, evidence_ids}`。category初期語彙は `aligned` / `tradeoff` / `independent` / `conditional`。basis固定値は `rule_analysis` / `observed_play` / `strategy_validation`。不明ならcategoryはnull。ルール上の局所的な競合から、全体の生存率や最適戦略を確定しない。得点がない場合はその範囲をnot_applicableとする。

### 15. hardware_affordances

`id`、`feature`、`exploited_as`、`refs`、`importance`、`evidence_ids`。feature初期語彙は `touchscreen` / `physical_key_layout` / `dual_dpad` / `screen_orientation` / `analog_input`。exploited_asは機能の説明と参照先を持つ。importance固定値は `required` / `supports` / `incidental` またはnull。

requiredはその性質を失うと対象ルールが成立しない場合、supportsはルールを支えるが別入力へ置換可能な場合。単なる対応機種や装飾的利用はメカニクスの特徴へ入れない。代替不可能性が未確認ならrequiredと断定しない。

### 16. derived_patterns

`id`、`pattern`、`basis`（元ルール等への型付き参照配列）、`reasoning`、`evidence_ids`、任意の `confidence`。

pattern初期語彙は `object_role_transformation` / `risk_reward_coupling` / `action_creates_future_hazard` / `input_effect_multiplexing` / `resource_conversion_loop` / `hardware_affordance_exploitation` / `player_induced_difficulty` / `automatic_action_via_spatial_relation`。

解釈としてのclaimは `inferred` とし、一次資料から明示的に確認したbasisと分ける。pattern名の一致だけで、同じ因果構造とみなさない。confidenceは0〜1またはnull、未較正なら省略する。

### 17. evidence と sources

`evidence.items` は `{id, claim, targets, status, references, reasoning, conflicts_with, confidence}`。

- claim：重要な記述を表す文字列必須。
- targets：レコード内の存在するJSON Pointerの配列必須。
- status：固定値 `explicit` / `inferred` / `uncertain`。
- references：`{source_id, location, observation_kind}` の配列。根拠が得られないuncertainなclaimは空配列を許し、gapsに理由を記録する。explicit/inferredは根拠必須。
- observation_kind：固定値 `implemented` / `documented` / `observed` / `reported`。コード・公式説明・プレイ・資料の記載を区別する。
- reasoning：文字列またはnull。inferredは必須。
- conflicts_with：食い違うclaim IDの配列。矛盾する資料を消さない。
- confidence：任意の0〜1数値またはnull。根拠状態の代わりにしない。

`sources` は `{id, type, url, local_path, revision, artifact_hash, retrieved_at, version, protocol}` の配列。type固定値は `source_code` / `official_manual` / `official_page` / `gameplay` / `author_commentary` / `secondary_source`。適用不能な属性は省略可能、不明ならnull。

コードはrevisionにコミット、locationにファイル・関数・行範囲。ページはURL・取得日と見出し等。配布物は版・ハッシュと内部パス。プレイはversion、操作・条件を記したprotocol、動画/観察記録の参照と時刻。urlまたはlocal_pathの少なくとも一方で参照可能にする。

## 記録粒度と用語の境界

### 分割基準

actionは「プレイヤーまたは制御対象が実行する機能」で分ける。左移動・右移動が方向パラメータだけ異なるなら同じmoveとし、mappingに方向を残す。同じボタンでも移動と攻撃を同時に起こすなら別actionへ接続する。速度の数値違いだけでactionを増やさない。automaticと直接入力で発動方式が異なる場合は別actionにする。

interactionはactor/targetの機能型、trigger、結果が同じならまとめる。無敵中と通常時で結果が変わる、特定状態でのみ反射する等の場合は別条件のレコードにする。単なる同一処理の呼び出し箇所違いは分割しない。

entityは機能・状態遷移・相互作用が同じinstance群の型。色や名称だけ違う敵を自動的に別entityへしない。衝突や役割が違えば別型とする。型参照から個体数や一対一の関係を推測しない。関係・効果に `binding` を付け、対象個体の選び方を記述できる。

variantは実質的なルール差で分割し、得点量や速度の調整だけなら原則同一rulesetの版情報として残す。ただし能力の成立・終了・戦略上の因果構造まで変わるなら分割する。mode名の違いだけでは分割しない。判断理由を `variant_split_reason` に保存する。

### 混同しやすい分類

| 語 | 境界 |
| --- | --- |
| capture / collection | captureは対象の制御・所属・保持状態を得るaction。collectionは回収が成立したtrigger。接触による自動回収を、入力actionとして創作しない。 |
| defend / evade | defendは防護・遮断・軽減機構を動かすaction。evadeは確認できる回避行動。通常moveが結果的に避けられるだけならmoveをevadeとして重複記録しない。 |
| transform / modify_state | transformは形態・型・機能の切り替え、modify_stateは数値・flag等の更新。health減少だけではtransformにしない。role変化の有無も別途確認する。 |
| attach / capture | attachは対象間の付着関係を作る。captureは制御・保持の獲得。両方が成立するときは根拠付きの別効果として記録する。 |
| absorb / reflect / destroy | absorbは受け止めて取り込む処理、reflectは方向・所属等を変えて戻す処理、destroyは対象を除去する処理。弾の消滅だけから吸収・資源化を推定しない。 |
| conversion / causal relation | conversionは入力から出力への資源・状態変換。enables/requiresは条件関係。単に同時増減するだけなら変換にしない。 |
| automatic / continuous | automaticは直接入力なしの発動、continuousは時間中の継続。押し続ける射撃はcontinuousでもautomaticとは限らない。 |
| score / advancement / termination | 加点、次段階へ進む、指定scopeが終了する現象を分ける。同一イベントが複数を起こす場合は参照で結ぶ。 |

他の語も試行中に曖昧さが見つかれば「定義・含める例・除外する例」を追加する。初期語彙を万能な分類とみなさない。

## 制御主体、個体、時間順序、持ち越し

`game.data.control` に `human_players: {minimum, maximum}`（整数またはnull）、`participation: simultaneous / alternating / single`、`relationship: solo / cooperative / competitive / mixed`（固定）、`controllers` を追加する。controllersは `{id, kind, controlled_entities, assignment, evidence_ids}`。kind固定値は `human` / `ai` / `system`、assignmentは割当・交代条件の説明。プレイヤー人数とplayer entityの数を同一視しない。

所有・所属はentity型のroleと分離し、object_relationshipsのowned_by等で表す。必要な `binding` は `{subject_selection, object_selection, cardinality, description}`。selection初期語彙は `triggering_instance` / `controlled_instance` / `owner_instance` / `all_instances` / `matching_instances`、cardinality固定値は `one_to_one` / `one_to_many` / `many_to_one` / `many_to_many`。確認できない値はnull。所属変更は関係更新として記録し、entity型自体の交換を必須としない。

条件付きルール・interactionに任意の `execution` を持たせる。形式は `{phase, before, after, simultaneous_policy, cooldown, delay, evidence_ids}`。phaseは確認した処理段階の名前、before/afterはルール等への型付き参照、simultaneous_policyは同時成立時の処理説明。cooldown/delayは `{value, unit, starts_on, ends_on}` またはnull。時間・triggerの根拠がない場合は補完しない。コード上の記述順と実プレイ上の同時性を区別する。

state_variablesの各記録に `lifecycle` を追加する。形式は `{reset_rules, carryover, evidence_ids}`。reset_rulesは `{on, refs, value, expression, description}` の配列、on初期語彙は `life_end` / `round_end` / `stage_end` / `run_end` / `run_start` / `manual_restart`。carryoverは `{across, preserved, conditions}` の配列、acrossは `life` / `round` / `stage` / `run`、preservedはbooleanまたはnull。例えばstage間の持ち越しとrun間保存を分ける。初期値が分かっていても全リセット契機で同じ値になるとはみなさない。

## 数量、生成、ランダム性

数量を扱う属性は単位と、絶対値か差分かを明記する。effectsに `value_mode: set / add / subtract / multiply`（固定）を必要に応じて付ける。位置やvectorの変更は対象状態と成分・座標系を示す。spawnはentity型、個数、生成位置の規則を記録する。画面上の見た目だけから内部単位を推定しない。

progression.dataに `random_processes` を追加する。形式は `{id, target_refs, trigger, mechanism, outcomes, distribution, frequency, evidence_ids}`。mechanism初期語彙は `random_selection` / `random_parameter` / `procedural_generation`。outcomesは確認した選択肢、distributionは `{kind, parameters, description}` またはnull、kind初期語彙は `uniform` / `weighted` / `custom`。frequencyは `{value, unit, expression}` またはnull。固定の生成周期はrandomとせずinteractionのtrigger・executionへ記録する。

確率・seedが分からなくても、ランダム処理自体が確認できればその事実と不明範囲を保存する。数回の観察頻度を真の確率として記録しない。乱数を使っていることと、到達可能な結果・分布が確認できたことを分ける。ランダム性を初期Similarityへ採用するかは別途検討する。

## 調査範囲の書式と確認状態

survey_scopeは以下のオブジェクトとする。

- `target`：対象platform/version/mode、コードrevisionまたは配布物hash。
- `methods`：`code_reading` / `document_reading` / `gameplay_observation` / `test_execution`（固定）の配列。
- `inspected`：source_id、ファイル・関数・節、観察sessionを特定する参照配列。
- `play_sessions`：`{source_id, duration, reached, inputs, initial_conditions, trace}` の配列。未プレイなら空配列と明記する。reachedは到達mode/stage等、traceは保存記録への参照またはnull。
- `excluded`：`{area, reason, detail}` の配列。reason固定値は `not_yet_investigated` / `unavailable` / `cost_deferred` / `out_of_scope`。
- `limitations`：未到達条件、版の不一致、環境差などの文字列配列。

coverageとclaim.statusは別軸。資料を一通り読んだが役割変化は合理的推定なら、coverageはconfirmed、該当claimはinferred。modeを一つだけ読んだならpartial。調査したが資料では決着しないならunknown、手付かずならnot_investigated。不存在は調査した範囲を限定してconfirmedと空配列、ゲームに得点機能自体がないならscoringはnot_applicableとして根拠を残す。

absence claimの対象は項目またはJSON Pointerとし、何をどの範囲で確認したかをclaim本文に書く。セクションのevidence_idsもその根拠に接続する。確認状態の数値集計だけから、調査品質を単一confidenceへ変換しない。

## 語彙と検証

既存の汎用分類を優先し、ID・原名・分類語を分ける。既存語に収まらなければ原記述と分類候補を残す。単一ゲーム専用語を共通語彙へ即採用せず、複数ゲームへの適用可能性を検討する。語彙変更には版と対応表を残す。

検査対象は型、列挙値、ID一意性、参照先の存在、根拠参照、必須の版情報、推定理由、unknownと不存在の区別、variant間の混同、同じ現象の意味のない重複。機械検査だけで因果の妥当性は確定しない。

初期の試行は3〜5本。候補はPAKU PAKU（少入力）、TUMIKI Fighters（役割・関係）、rRootage（mode差）など。これは選定案であり、全作の調査済みを意味しない。既存ページの状態と資料を再確認する。

提案時は、試行後にJSON Schema・語彙・粒度・費用を確定してから対象を増やす案だった。初期試行で0.1の記録基盤は実装したが、費用や全構造への適用は未確定。2026-10-07改訂では上記の共通チェック表に従って全ゲームの第1段階を進め、語彙・粒度の不足は調査中に版管理して解決する。主要ルールの説明とAtlas用の関係骨格の比較を分け、初期距離で条件の同一性を主張しない。Atlasの実装は[拡張案](../docs/history/atlas-plan-and-trials.md#aba-games-atlas-ビューア拡張案)の受入条件に従う。

## 架空ゲームの完全な記録例

以下は形式確認用の架空例。実在作品の調査結果ではなく、公式資料やコード・プレイの検証実績でもない。`record_kind: synthetic_example` を付け、実データの集計・Atlasへの入力から除外する。実際の調査レコードは `record_kind: researched` とする。

### 架空ルール（資料s1、example-1）

- E1：1人が1ボタンで駒を制御する。固定の2D表示でセル0・1・2を横に並べる。駒はセル0、点1個はセル1、壁1個はセル2にある。
- E2：生存中にボタンを押すたび、駒が右へ1セル進み1ターンが経過する。押していない間は状態が進まない。長押し反復、方向選択、連続移動はない。
- E3：駒が点のセルへ進入すると点を消し、得点を1増やす。倍率や他の得点イベントはない。
- E4：壁へ進入すると体力を1減らす。体力0でrunが失敗終了し、その後の押下は受け付けない。1回のrunにlifeやstageの別単位はない。
- E5：run開始時は位置0、体力1、得点0、点1個へ初期化する。run間の持ち越しはない。実装や実行可能な再開UIはこの架空ルールには付属しない。
- E6：E1〜E5がルールの全範囲であり、役割変化、所有・付着関係、資源変換、残留物、時間操作、段階進行、難易度変化、ランダム性、固有ハード利用はない。回収で点が消えて得点が増える処理は報酬イベントとして記録し、資源の交換とは定義しない。得点と生存の戦略的関係、derived patternの評価は行っていない。

この例のconfirmedは架空ルール内での確認状態だけを表す。partialは既知の得点規則と未調査の関係分類が混在する場合、not_investigatedはpattern抽出に未着手の場合を示す。後二者を「該当特徴なし」に変換しない。

```json
{
  "schema_version": "0.1-draft",
  "vocabulary_version": "0.1-draft",
  "record_kind": "synthetic_example",
  "game_id": "example-step",
  "variant_id": "example-step-standard",
  "catalog_work_ids": [],
  "surveyed_at": "2026-10-07",
  "survey_scope": {
    "target": {
      "platform": "abstract",
      "version": "example-1",
      "mode": "standard",
      "revision": null
    },
    "methods": [
      "document_reading"
    ],
    "inspected": [
      {
        "source_id": "s1",
        "location": "架空ルール E1〜E6"
      }
    ],
    "play_sessions": [],
    "excluded": [
      {
        "area": "実装・実プレイ",
        "reason": "out_of_scope",
        "detail": "記述例のみで、実行可能なゲームは存在しない"
      }
    ],
    "limitations": [
      "strategy_validationは未実施。実在作品や実装を裏付ける資料ではない。"
    ]
  },
  "sources": [
    {
      "id": "s1",
      "type": "official_manual",
      "local_path": "games/mechanics-data-plan.md",
      "version": "example-1",
      "retrieved_at": "2026-10-07",
      "notes": "架空ルール。source typeも記述形式を示すための値であり、実在の公式資料ではない。"
    }
  ],
  "game": {
    "coverage": "confirmed",
    "data": {
      "title": "Example Step（架空）",
      "author": "架空ルール作成者",
      "platforms": [
        "abstract"
      ],
      "implementation": [],
      "version": "example-1",
      "mode": "standard",
      "ruleset": "E1–E6",
      "variants": [
        "example-step-standard"
      ],
      "chronology_refs": [],
      "year": null,
      "date_basis": null,
      "control": {
        "human_players": {
          "minimum": 1,
          "maximum": 1
        },
        "participation": "single",
        "relationship": "solo",
        "controllers": [
          {
            "id": "c-human",
            "kind": "human",
            "controlled_entities": [
              "entity:player"
            ],
            "assignment": "1人が1個体を制御する",
            "evidence_ids": [
              "c1"
            ]
          }
        ]
      }
    },
    "gaps": [],
    "evidence_ids": [
      "c1"
    ]
  },
  "input": {
    "coverage": "confirmed",
    "data": {
      "devices": [
        {
          "id": "button",
          "category": "button",
          "original_name": "進むボタン",
          "evidence_ids": [
            "c1"
          ]
        }
      ],
      "signals": [
        {
          "id": "press",
          "device_id": "device:button",
          "category": "press",
          "evidence_ids": [
            "c1"
          ]
        }
      ],
      "mappings": [
        {
          "id": "step-input",
          "signal_ids": [
            "signal:press"
          ],
          "action_ids": [
            "action:step"
          ],
          "temporal_mode": [
            "instantaneous"
          ],
          "conditions": [
            {
              "refs": [
                "state:health"
              ],
              "expression": "health > 0",
              "description": "runが終了する前のみ"
            }
          ],
          "evidence_ids": [
            "c2"
          ]
        }
      ]
    },
    "gaps": [],
    "evidence_ids": [
      "c1",
      "c2"
    ]
  },
  "actions": {
    "coverage": "confirmed",
    "items": [
      {
        "id": "step",
        "category": "move",
        "continuous": false,
        "automatic": false,
        "conditions": [
          {
            "refs": [
              "state:health"
            ],
            "expression": "health > 0",
            "description": "生存中にのみ実行できる"
          }
        ],
        "notes": "押下ごとに位置を右へ1セル進める。長押しによる反復はない。",
        "evidence_ids": [
          "c2"
        ],
        "effects": [
          {
            "operation": "move",
            "target": "state:x",
            "value": 1,
            "value_mode": "add",
            "expression": null,
            "notes": "右方向を正としたセル座標"
          }
        ]
      }
    ],
    "gaps": [],
    "evidence_ids": [
      "c2"
    ]
  },
  "entities": {
    "coverage": "confirmed",
    "items": [
      {
        "id": "player",
        "original_name": "駒",
        "roles": [
          "player"
        ],
        "evidence_ids": [
          "c1"
        ]
      },
      {
        "id": "token",
        "original_name": "点",
        "roles": [
          "collectible"
        ],
        "evidence_ids": [
          "c3"
        ]
      },
      {
        "id": "hazard",
        "original_name": "壁",
        "roles": [
          "hazard",
          "obstacle"
        ],
        "evidence_ids": [
          "c4"
        ]
      }
    ],
    "gaps": [],
    "evidence_ids": [
      "c1",
      "c3",
      "c4"
    ]
  },
  "role_transitions": {
    "coverage": "confirmed",
    "items": [],
    "gaps": [],
    "evidence_ids": [
      "c6"
    ]
  },
  "interactions": {
    "coverage": "confirmed",
    "data": {
      "items": [
        {
          "id": "collect",
          "actor": "entity:player",
          "target": "entity:token",
          "trigger": {
            "category": "collision",
            "refs": [
              "entity:player",
              "entity:token"
            ],
            "description": "セル1への進入"
          },
          "conditions": [],
          "effects": [
            {
              "operation": "destroy",
              "target": "entity:token",
              "value": null,
              "expression": null
            },
            {
              "operation": "score",
              "target": "state:score",
              "value": 1,
              "expression": null,
              "value_mode": "add"
            }
          ],
          "binding": {
            "subject_selection": "controlled_instance",
            "object_selection": "triggering_instance",
            "cardinality": "one_to_one",
            "description": "当該セルの点1個を回収する"
          },
          "evidence_ids": [
            "c3"
          ]
        },
        {
          "id": "hit",
          "actor": "entity:player",
          "target": "entity:hazard",
          "trigger": {
            "category": "collision",
            "refs": [
              "entity:player",
              "entity:hazard"
            ],
            "description": "セル2への進入"
          },
          "conditions": [],
          "effects": [
            {
              "operation": "damage",
              "target": "state:health",
              "value": 1,
              "expression": null,
              "value_mode": "subtract"
            }
          ],
          "evidence_ids": [
            "c4"
          ]
        }
      ],
      "object_relationships": []
    },
    "gaps": [],
    "evidence_ids": [
      "c3",
      "c4",
      "c6"
    ]
  },
  "state_variables": {
    "coverage": "confirmed",
    "items": [
      {
        "id": "x",
        "original_name": "x",
        "category": "position",
        "scope": "entity",
        "owner": "entity:player",
        "value_type": "integer",
        "unit": "cell",
        "initial": 0,
        "bounded": true,
        "minimum": 0,
        "maximum": 2,
        "functions": [
          {
            "refs": [
              "action:step",
              "interaction:collect",
              "interaction:hit"
            ],
            "description": "セル位置を決める"
          }
        ],
        "lifecycle": {
          "reset_rules": [
            {
              "on": "run_start",
              "refs": [],
              "value": 0,
              "expression": null,
              "description": "新しいrun開始時に初期化"
            }
          ],
          "carryover": [
            {
              "across": "run",
              "preserved": false,
              "conditions": []
            }
          ],
          "evidence_ids": [
            "c5"
          ]
        },
        "evidence_ids": [
          "c2",
          "c5"
        ]
      },
      {
        "id": "health",
        "original_name": "health",
        "category": "health",
        "scope": "entity",
        "owner": "entity:player",
        "value_type": "integer",
        "unit": "hit",
        "initial": 1,
        "bounded": true,
        "minimum": 0,
        "maximum": 1,
        "functions": [
          {
            "refs": [
              "rule:run-end"
            ],
            "description": "run終了条件"
          }
        ],
        "lifecycle": {
          "reset_rules": [
            {
              "on": "run_start",
              "refs": [],
              "value": 1,
              "expression": null,
              "description": "新しいrun開始時に初期化"
            }
          ],
          "carryover": [
            {
              "across": "run",
              "preserved": false,
              "conditions": []
            }
          ],
          "evidence_ids": [
            "c5"
          ]
        },
        "evidence_ids": [
          "c4",
          "c5"
        ]
      },
      {
        "id": "score",
        "original_name": "score",
        "category": "score",
        "scope": "session",
        "owner": null,
        "value_type": "integer",
        "unit": "point",
        "initial": 0,
        "bounded": true,
        "minimum": 0,
        "maximum": 1,
        "functions": [
          {
            "refs": [
              "event:token-score"
            ],
            "description": "回収数の記録"
          }
        ],
        "lifecycle": {
          "reset_rules": [
            {
              "on": "run_start",
              "refs": [],
              "value": 0,
              "expression": null,
              "description": "新しいrun開始時に初期化"
            }
          ],
          "carryover": [
            {
              "across": "run",
              "preserved": false,
              "conditions": []
            }
          ],
          "evidence_ids": [
            "c5"
          ]
        },
        "evidence_ids": [
          "c3",
          "c5"
        ]
      }
    ],
    "gaps": [],
    "evidence_ids": [
      "c2",
      "c3",
      "c4",
      "c5"
    ]
  },
  "conversions": {
    "coverage": "confirmed",
    "items": [],
    "gaps": [],
    "evidence_ids": [
      "c6"
    ]
  },
  "causal_relations": {
    "coverage": "confirmed",
    "items": [
      {
        "id": "collect-score",
        "source": "interaction:collect",
        "relation": "increases",
        "target": "state:score",
        "conditions": [],
        "describes": [
          "interaction:collect",
          "event:token-score"
        ],
        "evidence_ids": [
          "c3"
        ]
      },
      {
        "id": "hit-health",
        "source": "interaction:hit",
        "relation": "decreases",
        "target": "state:health",
        "conditions": [],
        "describes": [
          "interaction:hit"
        ],
        "evidence_ids": [
          "c4"
        ]
      },
      {
        "id": "zero-end",
        "source": "state:health",
        "relation": "triggers",
        "target": "rule:run-end",
        "conditions": [
          {
            "refs": [
              "state:health"
            ],
            "expression": "health == 0",
            "description": "体力が0になったとき"
          }
        ],
        "describes": [
          "rule:run-end"
        ],
        "evidence_ids": [
          "c4"
        ]
      }
    ],
    "gaps": [],
    "evidence_ids": [
      "c3",
      "c4"
    ]
  },
  "space": {
    "coverage": "confirmed",
    "data": {
      "gameplay_dimensions": "1d",
      "rendering": "2d",
      "boundaries": [
        "bounded"
      ],
      "boundary_scope": "セル0〜2。セル2に入るとrun終了し、それ以上は移動しない。",
      "connectivity": [
        "linear",
        "grid"
      ],
      "scrolling": "none",
      "camera": "fixed",
      "persistence": []
    },
    "gaps": [],
    "evidence_ids": [
      "c1",
      "c6"
    ]
  },
  "time": {
    "coverage": "confirmed",
    "data": {
      "progression": "turn_based",
      "input_dependency": "action_advances",
      "manipulation": [],
      "timing_dependencies": []
    },
    "gaps": [],
    "evidence_ids": [
      "c2",
      "c6"
    ]
  },
  "progression": {
    "coverage": "confirmed",
    "data": {
      "structure": [
        "single_run"
      ],
      "advancement_conditions": [],
      "difficulty_changes": [],
      "random_processes": []
    },
    "gaps": [],
    "evidence_ids": [
      "c6"
    ]
  },
  "termination": {
    "coverage": "confirmed",
    "data": {
      "conditions": [
        {
          "id": "run-end",
          "scope": "run",
          "outcome": "failure",
          "category": "resource_depleted",
          "conditions": [
            {
              "refs": [
                "state:health"
              ],
              "expression": "health == 0",
              "description": "体力が0になる"
            }
          ],
          "effects": [],
          "notes": "以後の押下を受け付けない",
          "evidence_ids": [
            "c4"
          ]
        }
      ],
      "no_termination_scopes": [],
      "penalties_without_termination": []
    },
    "gaps": [],
    "evidence_ids": [
      "c4",
      "c6"
    ]
  },
  "scoring": {
    "coverage": "partial",
    "data": {
      "events": [
        {
          "id": "token-score",
          "trigger": {
            "category": "collection",
            "refs": [
              "interaction:collect"
            ],
            "description": "点を回収する"
          },
          "conditions": [],
          "effects": [
            {
              "operation": "score",
              "target": "state:score",
              "value": 1,
              "expression": null,
              "value_mode": "add"
            }
          ],
          "describes": [
            "interaction:collect"
          ],
          "evidence_ids": [
            "c3"
          ]
        }
      ],
      "modifiers": [],
      "score_survival_relation": {
        "category": null,
        "scope": "run",
        "basis": null,
        "explanation": "局所ルールは明示されているが、戦略上の結合分類はこの例では未調査。",
        "evidence_ids": [
          "c7"
        ]
      }
    },
    "gaps": [
      "得点と生存の関係の分類は未調査"
    ],
    "evidence_ids": [
      "c3",
      "c6",
      "c7"
    ],
    "field_coverage": {
      "/events": "confirmed",
      "/modifiers": "confirmed",
      "/score_survival_relation": "not_investigated"
    }
  },
  "hardware_affordances": {
    "coverage": "confirmed",
    "items": [],
    "gaps": [],
    "evidence_ids": [
      "c6"
    ]
  },
  "derived_patterns": {
    "coverage": "not_investigated",
    "items": null,
    "gaps": [
      "解釈パターンの抽出は行っていない"
    ],
    "evidence_ids": []
  },
  "evidence": {
    "coverage": "confirmed",
    "items": [
      {
        "id": "c1",
        "claim": "1人・1ボタン、駒と3セルの固定画面。",
        "targets": [
          "/game/data",
          "/input/data/devices",
          "/input/data/signals",
          "/entities/items/0",
          "/space/data"
        ],
        "status": "explicit",
        "references": [
          {
            "source_id": "s1",
            "location": "E1",
            "observation_kind": "documented"
          }
        ],
        "reasoning": null,
        "conflicts_with": []
      },
      {
        "id": "c2",
        "claim": "生存中の押下で右へ1セル移動し、1ターン進む。",
        "targets": [
          "/input/data/mappings",
          "/actions/items",
          "/state_variables/items/0",
          "/time/data"
        ],
        "status": "explicit",
        "references": [
          {
            "source_id": "s1",
            "location": "E2",
            "observation_kind": "documented"
          }
        ],
        "reasoning": null,
        "conflicts_with": []
      },
      {
        "id": "c3",
        "claim": "セル1の点は接触で消え、得点が1増える。",
        "targets": [
          "/entities/items/1",
          "/interactions/data/items/0",
          "/state_variables/items/2",
          "/scoring/data/events",
          "/causal_relations/items/0"
        ],
        "status": "explicit",
        "references": [
          {
            "source_id": "s1",
            "location": "E3",
            "observation_kind": "documented"
          }
        ],
        "reasoning": null,
        "conflicts_with": []
      },
      {
        "id": "c4",
        "claim": "セル2の壁に接触すると体力が1減り、0でrun失敗終了。",
        "targets": [
          "/entities/items/2",
          "/interactions/data/items/1",
          "/state_variables/items/1",
          "/termination/data/conditions",
          "/causal_relations/items/1",
          "/causal_relations/items/2"
        ],
        "status": "explicit",
        "references": [
          {
            "source_id": "s1",
            "location": "E4",
            "observation_kind": "documented"
          }
        ],
        "reasoning": null,
        "conflicts_with": []
      },
      {
        "id": "c5",
        "claim": "run開始で全状態と点を初期化し、run間持ち越しはない。",
        "targets": [
          "/state_variables/items"
        ],
        "status": "explicit",
        "references": [
          {
            "source_id": "s1",
            "location": "E5",
            "observation_kind": "documented"
          }
        ],
        "reasoning": null,
        "conflicts_with": []
      },
      {
        "id": "c6",
        "claim": "E1〜E6で定義したルールに役割変化、継続関係、資源変換、時間操作、進行段階、乱数、倍率、固有ハード利用はない。",
        "targets": [
          "/role_transitions/items",
          "/interactions/data/object_relationships",
          "/conversions/items",
          "/space/data/persistence",
          "/time/data/manipulation",
          "/time/data/timing_dependencies",
          "/progression/data",
          "/termination/data/penalties_without_termination",
          "/scoring/data/modifiers",
          "/hardware_affordances/items"
        ],
        "status": "explicit",
        "references": [
          {
            "source_id": "s1",
            "location": "E6",
            "observation_kind": "documented"
          }
        ],
        "reasoning": null,
        "conflicts_with": []
      },
      {
        "id": "c7",
        "claim": "得点と生存の関係の分類は未調査。",
        "targets": [
          "/scoring/data/score_survival_relation"
        ],
        "status": "uncertain",
        "references": [],
        "reasoning": null,
        "conflicts_with": []
      }
    ],
    "gaps": [],
    "evidence_ids": []
  }
}
```

要約例：押下で位置を進め、回収で加点し、危険物への接触が体力減少とrun終了を引き起こす。比較には入力駆動の移動、接触による報酬、体力による終了が使える。資料は架空ルールのみで、実装・プレイ確認、得点と生存の戦略的関係、解釈パターンは未調査である。
