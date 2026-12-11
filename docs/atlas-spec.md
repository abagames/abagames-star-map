# Atlasの仕様（Mechanicsビュー）

Mechanicsビューのデータをどう作り、どう表示するかの今の仕様。2026-12-11に、当初の拡張案（実装用契約案0.2-draft）を、その後の試行・点検・著者の判断を反映した現行の内容に書き直した。経過と判断の原文は[Atlasの拡張案と試行](history/atlas-plan-and-trials.md)、[tokenの点検](history/atlas-token-audits.md)、[変更の記録](history/changelog.md)、表示の判断は[DESIGN.md](../DESIGN.md)にある。

値の正本は生成器（`scripts/build-atlas*.py`）と、生成物の `data/atlas/manifest.json` である。この文書と食い違うときは生成器が正しく、この文書を直す。

この時点の版：

| 項目 | 版 |
| --- | --- |
| 生成物の形式 | `atlas-0.1` |
| 生成器 | `build-atlas.py` 0.9.2 |
| profile | `stage1-core-sets-v1` |
| feature | `stage1-core-sets-v1/tokens-1.2` |
| 射影 | `umap-precomputed-0.2` |
| 群 | `clusters-0.6` |
| 記録のschema・語彙 | 0.1・0.6 |

## 目的と読み方の限界

調査した作品のルールの骨格を比べ、似たルールの作品、見た目やジャンルを越えた構造の近さ、まとまりから離れた作品を探せるようにする。

- 比べるのは第1段階で確認した主要ルール（[共通チェック表](../games/mechanics-data-plan.md#第1段階atlas共通チェック表)の15項目）だけで、作品の全ルールではない。
- tokenは条件や数量を落とした関係の骨格である。共有していても、条件や量まで同じとは言わない。
- 地図上の位置は近傍を見つけるための近似で、「遠い＝違う」「空白＝未探索」「まとまり＝ジャンル」とは読まない。似ているかどうかは元の距離で判断する。
- 群・Isolationは調査した作品の中での相対的な値で、ジャンル・新規性・優劣を表さない。
- 人間による探索の評価は、まだしていない。

## 生成の流れ

```text
調査記録（games/mechanics/*/*.json）＋項目別チェック（stage1-checks.json）
→ build-atlas.py           特徴token・距離・近傍       manifest, variants, features, distances, neighbors
→ build-atlas-layout.py    UMAPの射影・指標             layouts
→ build-atlas-clusters.py  群・Isolation                 clusters（layoutsとmanifestに追記）
```

コマンドは[READMEの「Mechanicsのデータ生成」](../README.md#mechanicsのデータ生成)にある。射影だけは `uv` で版を固定して実行し、ほかは標準ライブラリで動く。

- 前段を実行すると、後段の古い生成物を消す。古い座標や群が新しい距離と組み合わさらないようにするため。
- 正規の調査記録は読むだけで、書き換えない。
- 記録の `record_sha256` が項目別チェックの値と違えば、生成を止める。
- 調査記録・チェック記録・語彙・カタログ（`data/works.json`）を変えたら、3つとも順に実行し直す。

## 生成物

`data/atlas/` の7ファイル。キーは `variant_id`、作品への接続は `game_id`、カタログ（Categories / Timeline）への接続は `catalog_work_ids`。

| ファイル | 中身 |
| --- | --- |
| `manifest.json` | 各版、入力ファイルと生成物のSHA-256、重み・カテゴリ・slot・tokenの定義、件数、除外したvariantと理由、根拠規則で外したtoken、射影の条件と評価、群の条件と評価、指標の定義と相関。最後に書く |
| `variants.json` | variantごとの作品・カタログとの対応、カテゴリの状態、比較・配置の可否と理由、Inputの分類、表示用の年・platform、資料のURL。`catalog_coverage` はカタログ項目とvariantの対応 |
| `features.json` | variant → カテゴリ → token。各tokenに元の行のJSON Pointerとclaim ID、根拠の種類 |
| `distances.json` | 対称な距離行列と並び順、nullの理由、カテゴリ別の距離（上三角） |
| `neighbors.json` | variantごとの似ている作品（他の作品から最大3本）と同じ作品の別variant、距離、カテゴリ別の寄与、共有点と相違点 |
| `layouts.json` | Mechanicsの座標と射影の状態、指標の値・根拠・nullの理由 |
| `clusters.json` | 群の条件、段ごとの群と構成員、名前のtoken、確かさ、代表作、境界の作品 |

## 対象

1点は調査した1つのvariant（ルールの版）。2026-11-07の時点で521 variant（511作品）が対象で、すべてが比較・配置できる。

次のいずれかに当たるvariantは比較から除き、`variants.json` と `manifest.json` に理由のコードを残す。

| コード | 条件 |
| --- | --- |
| `not_researched` | 架空例など、`record_kind` が `researched` でない |
| `reference_check_failed` | 記録の参照検査に失敗した |
| `check_identity_mismatch` | 記録とチェック記録の `game_id`・`variant_id` が違う |
| `check_not_eligible` | チェック記録で必要項目確認済み・eligibleになっていない |
| `target_version_unknown` | 調査した版が決まっていない |
| `check_selection_mismatch` | チェック記録が採用した行と記録が合わない（`record_ids` の欠けなど） |
| `record_gap` | 行動の効果が自由文にしかないなど、記録に欠けがある |
| `category_incomplete` | 8カテゴリのどれかが未確認 |
| `no_confirmed_action` | 確認済みの行動が1つもない |

カタログとの対応（`catalog_coverage`）：カタログ527項目のうち、調査対象外の24項目（ツール・ライブラリ・文章など）はMechanicsに点を持たない。カタログにない11作品（補足候補として調査したもの）は、Mechanicsにだけ点を持つ。

## 特徴token

### カテゴリと重み

| カテゴリ | 重み | 主なtoken（`TOKEN_DEFINITIONS` が正本） |
| --- | --- | --- |
| Input | 1 | `signal=`、`temporal=`、`signal>action=`、`key_range=`（キーの選び方自体が操作のとき） |
| Actions | 1 | `action=<category>`、連続・自動の組み合わせ |
| Interactions | 1.5 | `interaction=<actor役>|<operation>|<target役>`、`trigger_op=<trigger>|<operation>`、`relation=<subject役>|<relation>|<object役>` |
| Role transitions | 1.5 | `transition=-{外れる役}+{付く役}` |
| Resource conversion | 1.5 | `state=<category>`、`conversion=<入力>|consumed=<bool>><出力>` |
| Space/Time | 1 | 次元・境界・接続・スクロール・カメラ・残留物、時間の進み方・入力への依存・時間操作・`timing=` |
| Scoring | 1 | `score_trigger=`、`score_modifier=` |
| Progression | 1 | `structure=`、`advancement=`、`difficulty=<方向>|<対象>`、`termination=<scope>|<outcome>|<category>`、`penalty=` |
| Purpose | 1.5 | 操作の目的 `purpose=`、`signal>purpose=`、`item>purpose=`（語彙0.6） |
| Mechanic tags | 0.5 | 作品単位のタグ `tag=`（著者の2023年のタグ、または調査者の判断） |

最初の8カテゴリの重みは著者の原案（確定値ではない）、Purpose・Mechanic tagsの重みは見落としの点検の試行で決めた（著者、2026-11-06）。重みの変更は著者が決める。

### tokenにしないもの

- 数量・式・確率・自由文の条件・可逆性・`score_survival_relation`・`derived_patterns`・`hardware_affordances`・描画。ID・原名・platform・年・実装名。詳細と比較の表示には残す。
- ローカルIDの文字列。参照先の汎用分類と役で表す。役の集合は1つずつの役に分ける（tokens-0.2）。他の役も持つ実体の `target` 役からは作らない（tokens-0.6）。
- 推定（inferred/uncertain）のclaimだけに支えられた行。明示claimを1つ以上含む行はtokenにする。例外はMechanic tagsで、調査者の判断のタグもtokenにする（tokens-1.0）。
- 自由文の `(unverified)`・`(inferred)` は、それが効く対象そのものを確定できないと述べる行だけ外す。判断は生成器の `LABEL_DECISIONS` に行ごとに書き、未判断のラベル付きの行があれば生成を止める。
- メニューの一時停止（`usage=menu` の時間操作、tokens-0.3）と、1フレーム内の処理順（`timing=sequence`、tokens-0.5）。
- 作品の特徴でない処理（`CONSTRAINT_EXCLUSIONS`）：jsgame256の文字数制約によるやり直し（tokens-0.4）、ミスの後や出現時の無敵と、出現直後の敵の猶予（tokens-0.7）。記録には残す。
- きっかけを持たない毎updateの継続処理の `trigger_op`（tokens-0.8）。
- 4割以上のvariantが持つありふれたtoken（tokens-0.9、`COMMON_DROP`・`COMMON_INVERT`）。反対側に意味があるものは「〜がない」token（例：`absent:state=score`）に置き換え、それ以外は消す。ほぼ半々のものは残す。
- 操作の分類を言い直すだけの目的の `signal>purpose=`（tokens-1.1）。

除外したtokenと理由は、すべて `manifest.json` に書き出す。

### カテゴリの状態

カテゴリごとに、必要slotを確認してtokenがある（`known_present`）、確認して不存在（`known_absent`）、未確認（`incomplete`）を区別する。不明を不存在に読み替えない。確認済みでも使えるtokenが外れて空になったカテゴリは `incomplete` とする。

## 距離

カテゴリgのtoken集合を A_g、B_g とする。

```text
d_g = 1 - |A_g ∩ B_g| / |A_g ∪ B_g|      （和集合が空でないカテゴリだけ）
D(A,B) = Σ w_g × d_g / Σ w_g              （和はactiveなカテゴリ）
```

- 両方とも空のカテゴリは分子・分母に入れない。片方だけ空なら d_g=1。
- Mechanic tagsは、両方がタグを持つときだけ比べる。タグの一覧は網羅的でなく、タグがないことは仕組みがないことを意味しないため。
- activeなカテゴリがなければ距離はnull（`no_active_category`）。自己距離は0。値は0〜1で対称だが、三角不等式は保証しない。

## 似ている作品

- 元の距離の小さい順に、他の作品を最大3本選ぶ。作品ごとに最も近いvariantを代表にし、同じ距離なら `game_id`、`variant_id` の辞書順。同じ作品の別variantは別枠にする。
- 距離が `close_limit`（0.7）以上の相手は似ている作品として扱わない。1本もなければ「No close games」と表示する。上位3本は比較と検査のため `close=false` で残す（著者、2026-11-05。値は2026-11-06に決め直した）。
- 似ている理由は、共有tokenのあるカテゴリを、重み×共有の割合の大きい順に最大3つ選ぶ。相違点は、片側だけのtokenがあるカテゴリを寄与の大きい順に最大3つ選ぶ。共通の不存在は理由にしない。

## 群

元の距離で群を作る。2Dの座標からは作らない。

- 平均連結の階層クラスタリングを、高さ0.64・0.73・0.76の3段で切る（細かい段から粗い段。2026-11-06に分布に合わせて決め直した）。
- 異なる作品が3本以上ない群は数えない。同じ作品のvariantだけの群も数えない。
- **確かさ**：切る高さを±0.025、各カテゴリの重みを±20%変えたそれぞれで、構成員の重なり（Jaccard）が最も大きい群を探す。すべての場合に0.5以上なら確かな群とする。確かでない群はデータに残すが、表示しない（著者、2026-10-23）。
- **名前**：群の作品の6割以上が持つtokenを、群内と群外の割合の差の大きい順に最大3つ選ぶ。全作品の3割以上が持つtokenは使わない。同じ事実を別カテゴリで述べるもの（入力と操作、アイテムの取得、得点のきっかけ、規則によるプレイヤーの除去と失敗の終了）は1つの観点として、観点ごとに1つだけ選ぶ。該当するtokenがなければ名前のない群になる。
- **カードの値**：全員が持つtoken、群内で割れているtoken（3〜7割）、代表作（群内の平均距離が最小）、境界の作品（他の群のほうが平均で近い）。

## 射影

UMAP、`metric=precomputed`、2次元、`n_neighbors=min(5, N−1)`、`min_dist=0.1`、`random_state=42`。パッケージの版と並び順は `manifest.json` に固定する。seed 0〜3でも射影し、近傍の一致と信頼度を評価として記録する。

- `n_neighbors=5` は、当初の15より近い作品の一致が高いため（著者、2026-10-23）。
- variantが5未満か、異なる作品が3本未満なら射影しない（`not_enough_comparable_variants`）。座標が有限でない点は `projection_failed` とし、配置しない。
- 欠けた距離を1や平均で埋めて射影しない。孤立した点を中央や端へ人工的に置かない。
- 前の版の配置への整列は行っていない（`alignment` はnull）。

## 指標

`layouts.json` の `axes` に、variantごとの値・根拠・nullの理由を持つ。2026-11-05にAxesビューを廃止したので、軸ではなく、色・一覧の並べ替え・詳細の「Measures」に使う。

| 指標 | 定義 | 使う場所 |
| --- | --- | --- |
| Signal variety | ゲーム中の入力の対応が参照する信号の種類の数 | Inputの色のDiscreteを「one kind」「several kinds」に分ける。並べ替え |
| Automation | 機能的な行動のうち自動のものの割合（0〜1）。自動かどうか不明な行動があればnull | 色、並べ替え |
| Role swaps | 役が外れて別の役が付く、同じ実体の変化の種類の数 | 並べ替え |
| Year | カタログ項目の最初の年（推定を含み、その旨を持つ）。調査した版の年ではない | 色（Year）、並べ替え |
| Isolation | 他の作品の最も近い3本への平均距離。3本に満たなければnull | 色、並べ替え |

数値の大きさを複雑さや優秀さと読まない。Rule count（規則の量）は記録の行数との相関が0.84で、記録の量を測っていたため外した（著者、2026-10-23）。

## 表示

### 読み込みと版

- Mechanicsを初めて開いたとき（またはCategories / TimelineでAutomation・Isolationの色を選んだとき）に生成物を読み、`manifest.json` の版と各ファイルのSHA-256を照合する。`crypto.subtle` を使うので、`127.0.0.1` などの安全な文脈で開く。
- ビューアが対応する版は `mechanics.js` の `SUPPORTED`（形式・feature・射影・群）。feature・射影の版が違えばMechanicsを出さず理由を示し、Categories / Timelineはそのまま使える。群の版だけ違えば、群の表示だけを省く。
- ブラウザでは距離・射影・群を計算しない。

### ビューの切り替え

- ヘッダーのCategories / Timeline / Mechanics（C・T・M）。Categories / Timelineはカタログ項目、Mechanicsはvariantの点。
- 切り替えでは、カタログ項目とvariantの対応に従って点を動かす（1対1は移動、複数variantは分かれる・合流する、対応がなければ薄れて消える・現れる）。選択中の作品か画面中央の点を基準にし、モーション低減の設定では即座に切り替える。

### 選択と詳細

- 複数variantの作品は、標準版を推定せずvariantを選ばせる。調査対象外の作品は「Not mapped in Mechanics」と理由を示し、「Show in Categories」などで元のビューへ移れる。カタログ外の作品は、画像・リンクがない旨と資料のURLを示す。
- 詳細には次を出す。
  - 似ている作品：寄与バーと「Shared most in」
  - Compare：共有・片側だけをカテゴリごとに並べる
  - Rule structure：規則の構造
  - Measures：上の5指標
  - Groups：属する確かな群
- 著者の言明だけに基づく記録には、その旨を示す。
- 詳細の規則の骨格にhover・focusすると、その骨格を持つ全variantを光らせ、件数を示す。
- 選択中は、同じ作品のvariantを細線で、似ている作品を点線の輪と線で示す。線の太さは元の距離による。
- 直接リンク：`#view=mechanics&variant=<id>`、`#view=mechanics&group=<id>`。以前の `#view=axes` はMechanicsで開く。

### 群の表示

- 確かな群だけを、構成員の点を中心とする円の集まりとして薄く塗る。段は全体が収まる倍率との比で切り替える（1.8倍未満は粗い段、3.5倍未満は中間、それ以上は細かい段）。
- 名前は代表作の上に、群に偏るtokenの最初の2つを出す。名前のない群は地図に名前を出さず、カードで「A group with no distinctive rules」と示す。
- 名前か塗りを押すと群のカードを開く。

### 色

Colorは全ビュー共通で、Image / Year / Platform / Input / Automation / Isolation の6つ（既定はImage）。

- Platformは、Categories / Timelineではカタログの分類、Mechanicsでは調査した版の動作環境。
- Inputは、信号の分類で Discrete（one kind / several kinds）/ Continuous / Gesture / Mixed / Automatic only / Unknown。
- Year・Automation・Isolationは色の帯で示す。カタログ項目は、対応するvariantの値がそろえばその値、異なれば「variants differ」、対応がなければ「not compared」。
- Image以外の色では、拡大して画像に替わった点に作品の色の1px枠を付ける。

### 一覧

Searchの欄が一覧を兼ねる。Mechanicsでは調査したvariantの後に、調査対象外のカタログ項目を続ける。Sortで5指標の大きい順に並べ替える（不明は最後）。

## 変更の手順

- **記録・チェック・カタログの変更**：3つの生成器を順に実行する。似ている作品・群・座標が変わるので、変化を数えて[変更の記録](history/changelog.md)に書く（数え方は[AGENTS.md](../AGENTS.md)）。
- **tokenの規則の変更**：`FEATURE_VERSION`（`tokens-x.y`）を上げ、`TOKEN_DEFINITIONS` に著者の判断の日付を書き、`mechanics.js` の `SUPPORTED.feature` を合わせる。
- **群の条件の変更**：`CLUSTERS_VERSION` と `SUPPORTED.clusters` を上げる。
- **射影の条件の変更**：`PROJECTION_VERSION` と `SUPPORTED.projection` を上げる。
- **重み、token・群・射影の条件**：変えるかどうかは著者が決める。エージェントは試算と案を示す。

## まだしていないこと

- 数量・条件を比べるtoken（`condition-sets`）、独立した因果関係を距離に入れること。
- Coverage・Diversity・Density・Novelty。Isolationは年代の順を見ないので、Noveltyの代わりにしない。
- 前の版の配置への整列と、版の間の差分の記録。
- 実機・利用者による探索の評価。画像を取得できる環境での表示密度。
