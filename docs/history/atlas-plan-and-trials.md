# Atlasの拡張案と試行（2026-10-07〜2026-10-24）

2026-12-11に、ルートにあった4つの文書（`atlas-extension-plan.md`、`atlas-trial-1.md`〜`atlas-trial-3.md`）を1つにまとめた。本文は各時点のままで、数字・パス・「次の作業」「計画」などの言い方も当時のもの。見出しは1段下げ、文書の間で重なる見出しには「試行1：」などを付けた。今の仕様は[Atlasの仕様](../atlas-spec.md)にある。

| 章 | 日付 | 内容 | 主な著者の判断 |
| --- | --- | --- | --- |
| [拡張案](#aba-games-atlas-ビューア拡張案) | 2026-10-07〜2026-11-05 | 2D Visualization Specificationとレビューをまとめた設計案、試行の指示、実装用契約案（0.2-draft） | 根拠の種類と確定していない値の扱い（10-22） |
| [試行1](#atlas-試行1の報告特徴距離近傍) | 2026-10-22 | 特徴token・距離・近傍（523 variant） | Interactionsを単独の役に分ける（tokens-0.2）、生成物をリポジトリに入れる |
| [試行2](#atlas-試行2の報告射影とaxes) | 2026-10-22〜10-23 | UMAPの射影と初期Axes | n_neighbors=5（umap-precomputed-0.2）、メニューの一時停止を外す（tokens-0.3） |
| [試行3](#atlas-試行3の報告群群の名前規則の量孤立度) | 2026-10-23 | 群・群の名前・規則の量×孤立度 | 確認事項5つを案どおり、jsgame256のやり直しを外す（tokens-0.4）、不安定な群を出さない |

## ABA Games Atlas ビューア拡張案

2026-10-07の著者による2D Visualization Specificationとレビューをまとめた設計案。同日の初期調査後の指示に基づき、全ゲームの第1段階調査と初期比較profileの必要項目を揃えた。第1段階は2026-10-22に完了した（対象508候補の必要15項目確認、実523 variantの第二読。[第1段階調査記録](../../games/mechanics-stage1.md#最終の到達状態)）。2026-10-22に、完了後の状態と著者判断（根拠の種類と確定していない値の扱い）をこの案へ反映した。2026-10-22〜23に試行1（特徴・距離・近傍）と試行2（射影・Axes）を終え、2026-10-23にMechanics / Axesビューの初版を実装した。同日、類似の理由と群の見せ方、規則の量×孤立度の軸を試す試行3を計画・実施し、著者の判断を受けてビューア第2版を実装した（[次の作業](#試行3群似ている理由規則の量孤立度2026-10-23計画)）。著者案の探索体験を維持し、未調査の扱い・射影の解釈・既存ビューとの統合はレビューからの修正提案として記録する。

調査方法と正規データは[ゲームメカニクスデータ拡充方針](../../games/mechanics-data-plan.md)を参照する。このファイルはKBから派生したビューアの設計文書であり、個別ゲームのメカニクスを確定する資料ではない。

### 次の作業（2026-10-22、別セッションはここから読む）

著者は2026-10-22にこの案を進めることを指示した。作業は試行1→試行2→ビューア実装→試行3→ビューア第2版の順で、各試行の終わりに報告して著者の判断を受けてから次へ進む。以下の各節（契約案を含む）は仕様であり、この節が作業の範囲と順序を決める。

#### 試行1：特徴・距離・近傍（2026-10-22完了）

2026-10-22に生成器・検査・生成物を作り、[試行1の報告](#atlas-試行1の報告特徴距離近傍)を書いた。同日の著者判断で、Interactionsのtokenを案(d)（単独の役、`actor役|operation|target`と`trigger|operation`の2断片、feature版tokens-0.2）へ変え、チェック記録のID取り違え2件を原資料で再確認して修正し、別game_idの移植版はregistryの区分のままとした。523/523 variantが配置候補。残りの確認事項も同日に著者判断済み（カテゴリをまたぐ要約・語彙版・分類値nullの行は現行のまま、生成物はリポジトリに入れる、後始末の断片は試行2の後に判断）。以下は試行1の指示（当初の範囲）。

- **範囲**：`stage1-core-sets-v1` profileで、実523 variantの特徴token、距離、近傍を生成する。射影（UMAP）、Axes、ビューアのUI変更は含めない。
- **入力**：正規調査JSON（`games/mechanics/*/*.json`、researchedのみ）、[項目別チェック](../../games/mechanics/stage1-checks.json)のslot判定と採用Pointer（`selection`）、[語彙](../../games/mechanics/vocabulary.json)、[registry](../../games/mechanics/registry.json)。チェック記録の`record_sha256`と記録の実hashが一致しないvariantは生成を止めて報告する。正規データは書き換えない。
- **生成器**：`work-star-map/scripts/build-atlas.py`。試行1は標準ライブラリだけで書く。
- **出力**：`work-star-map/data/atlas/` の manifest.json、variants.json、features.json、distances.json、neighbors.json（形式は「生成データの契約」）。layouts.jsonは試行2で作る。ビューアはまだこれらを読まない。
- **検査**：「検証用固定例と受入条件」の人工データ例を、`work-star-map/tests/` の検査として実装する。生成物の構造検査（行列の対称性・値域・対角0、近傍のgame重複除去、tokenの根拠Pointer）も含める。
- **成果物**：`work-star-map/atlas-trial-1.md` に試行の報告を書く。内容は次のとおり。
  - 生成数、配置候補・除外の数と理由、根拠規則で外したtokenの一覧（manifestと同じ）
  - 語彙版の混在と記録の粒度差の点検結果
  - 代表ペア（近い・遠い・行数の少ない記録どうし・著者の言明だけの記録を含む）の類似理由と相違を原資料へ戻って照合した結果
  - 重みを±20%変えたときの上位3近傍の重なり
- **著者に判断を仰いで止まる所**：重み・profile・token定義を案から変える前、語彙版の対策を選ぶ前、規則の文言だけで外すか決まらないtokenがあるとき。

#### 試行2：射影とAxes（2026-10-23完了）

2026-10-22に射影・Axesの生成器と`layouts.json`を作り、[試行2の報告](#atlas-試行2の報告射影とaxes)を書いた。2026-10-23の著者判断で、射影はn_neighbors=5とし（projection `umap-precomputed-0.2`）、メニューの一時停止をtokenから外し（feature `tokens-0.3`）、入力と自動の両方で発動していた4作品のactionを記録側で分割し、Axesの重なりは同点候補の一覧と表示時の並べ方を併用することにした。後始末の断片は現行のまま進め、HOARD SPOUTの記録の見直しをBACKLOGの候補とした。523/523 variantを射影済み。以下は試行2の指示（当初の範囲）。

試行1の結果を著者が確認してから行う。UMAP等の外部moduleは`uv`で導入してよい（著者、2026-10-22）。projectのPythonへ直接pip installせず、`uv run --with <package>==<version>` 等で版を固定して実行し、使った版をmanifestへ記録する。「射影条件と配置の更新」「初期Axesの定義」に従ってlayouts.jsonを作り、複数seedでの元空間近傍と2D近傍の一致率を報告する。

#### ビューア実装（2026-10-23初版）

2026-10-23に、著者の指示でStar / Timelineを残したままMechanics / Axesを加えた。実装した範囲と判断は[DESIGN.md](../../DESIGN.md#mechanics--axes-ビュー--2026-10-23)、検証結果は[README](../../README.md#検証)。実機・利用者による探索評価は未実施。以下は当初の指示。

「既存星図との統合案」「UI状態と遷移」以降に従い、既存のStar/Timelineを壊さずにMechanics/Axesを加える。ブラウザ側は依存のない静的実装という既存方針（[README](../../README.md)）を保つ。

#### 試行3：群・似ている理由・規則の量×孤立度（2026-10-23計画）

2026-10-23に生成器・検査・生成物を作り、[試行3の報告](#atlas-試行3の報告群群の名前規則の量孤立度)を書いた。同日、著者は確認事項5つをすべて案のとおりとした（群の名前ではInputとActionsを1つの観点にする、不安定な群は名前なし、得点の`timeout`は表示を変えて語彙の確認をBACKLOGへ、Rule count・Isolationを選択肢に出す、境界はsilhouette）。同日の追加判断で、ありふれた要素を群の名前から外し、不安定な群を表示しないことにし、jsgame256のやり直し処理を比較から外した（feature `tokens-0.4`）。続く[token点検](atlas-token-audits.md#atlas-token点検不適切な要素と自明な要素)の判断で、処理順の`timing=sequence`を外した（feature `tokens-0.5`）。これを反映し、ビューア第2版を実装した（[DESIGN.md](../../DESIGN.md#mechanics--axes-第2版群と似ている理由--2026-10-23)）。以下は試行3の指示。

著者は2026-10-23に、全体図で「ある作品の近くの作品がなぜ似ていると判断されたか」「ある固まりがどういう理由で固まっているか」が分かる見せ方を求め、次の形で試行3を計画することを指示した。

- 似かたの地図（Mechanics）には、元の距離から作った群の領域と、その特徴tokenによる名前、近傍線を載せる。
- Axesに「規則の量 × 孤立度」を加える。群は色で示し、共有点から地図を光らせる操作は両ビューで使う。
- 試作では両軸の相関を測り、十分に低くなってから軸として採用する。

背景：2D配置の近傍再現は低い（試行2、10近傍の一致0.374）。このため、近さ・固まりの説明は画面上の位置ではなく、元の距離とtokenから作る。また当初の珍しさの案（持つtokenの平均希少度）は、2026-10-23の集計で規則の量との相関が0.64あった。1作品だけが持つtoken 793/1874種の多くは組み合わせ型のtoken（conversion 260、interaction 245、relation 153、transition 67）で、記録の組み合わせの細かさを反映している。そのため珍しさは元の距離による孤立度に置き換える。

進め方は試行1・2と同じ：オフラインの生成と報告を先に行い、著者の判断を受けてからビューア第2版へ進む。

**生成（オフライン）**

- **群**：`distances.json`の元の距離に階層クラスタリング（平均連結を初期値とする）をかけ、variant単位で群を作る。2D座標からは作らない。
  - 切る高さは複数段で出す。粗い段・細かい段は、ビューア第2版で縮尺に応じた名前の出し分けに使う候補とする。
  - 最小の大きさ（初期値：異なるgame 3本以上）に満たない群は「群に属さない」とする。
  - 同じgameの複数variantだけでできた群は、群として数えない。
  - 群の大きさはvariant数とgame数の両方で記録する。距離nullのvariantは群に入れず、理由を記録する。
- **群の確かさ**：重みを±20%変えたときと、切る高さを前後させたときに、同じ群がどれだけ残るかを記録する（例：メンバーの重なり率）。残らない群は不安定とし、名前を付ける対象にするかは著者が判断する。
- **群の名前（特徴token）**：群内の出現率と群外の出現率から、群に偏るtokenを最大3件選ぶ。
  - 群内の出現率、全体の出現率、件数をそのまま保存する。
  - 全体の大半が持つtoken（例：2D 503/523、endless 424/523）は、偏りの計算で自然に落ちることを確認する。
  - 名前は既存の`tokenText`の書き方で表示する。条件・数量を落としたtokenなので「骨格が共通」の意味であり、ジャンル名・著者の分類ではない。表示では生成された要約であることを示す。
- **群のカード用の値**：
  - 全員に共通するtoken
  - 群内で割れているtoken（群内の出現率が中間のもの）
  - 代表作：群内の他メンバーとの平均距離が最小のvariant
  - 境界の作品：他の群との最小距離が自群の平均距離より小さいvariant
- **規則の量**：比較profile内で確認済みの異なるtokenの数。記録の細かさにも左右されるので、ゲームの複雑さや優秀さと解釈しない。
- **孤立度**：元の距離で、同じgameを除いた最も近い3作品（Nearestと同じ代表variantの選び方）への平均距離。
  - 比較できる作品が3本に満たない場合はnullとし、理由を記録する。
  - 時間を考慮しないため、「将来の分析指標」のNoveltyではない。調査済み523 variantの中での相対値であり、世界的な新規性も意味しない。
- **相関の確認**：
  - 規則の量と孤立度の順位相関を出す。採用の目安は|ρ|<0.3とし、目安自体も報告で著者に確認する。
  - 目安を超えた場合の代替案を比較して報告する：(a) 規則の量を軸から外して点の大きさにする、(b) 規則の量の影響を回帰で除いた残差を孤立度とする。
  - あわせて、孤立度と次の値との相関も確認する：記録の行数、active categoriesの数、著者の言明だけの記録かどうか。記録の薄さが孤立に見えていないかを調べるため。
- **2Dとの整合**：群のメンバーがUMAP上でどれだけまとまっているか（2Dの近い5点のうち同じ群の割合など）を測る。ビューア第2版で、群を領域として描くか、色・輪郭だけにするかの判断材料にする。

**出力**

- `data/atlas/clusters.json`を新設し、群の版`clusters-0.1`をmanifestに記録する。群の一覧、各段のメンバー、特徴token、確かさ、代表作、境界の作品を含める。
- `layouts.json`のAxesに`rule_count`と`isolation`を加える。値・根拠・null理由の形式は既存の軸と同じ。
  - 相関の確認で採用が決まるまでは、`axes_available`に含めても選択肢には出さない。
  - ビューアの対応版（`SUPPORTED`）の更新はビューア第2版で行う。
- feature版・距離・射影は変えない。

**検査**：人工データで次を確かめる。
- 同じtokenの作品は同じ群に入る。
- 全員が持つtokenは名前に選ばれない。
- 同じgameのvariantだけの群は数えない。
- 特徴が完全に同じ作品の孤立度は0になる。
- 比較相手が足りない作品はnullになる。

生成物の構造検査（群のメンバーが重複しない、hashの一致）も`tests/atlas-build.py`へ加える。

**報告**：`work-star-map/atlas-trial-3.md`に次を書く。
- 群の数・大きさの分布、群に属さない作品の数
- 各群の名前（特徴tokenと出現率）と確かさ
- 主な群のうち数群について、メンバーの記録を原資料へ戻って照合した結果。名前がメンバーの規則を正しく言い表しているか、どこで外れるかを見る。
- 孤立度の上位・下位の作品と、記録の薄さとの関係
- 規則の量と孤立度の相関と、代替案の比較
- 2Dとの整合

**著者に判断を仰いで止まる所**：
- 連結法・切る高さ・最小の大きさを初期値から変えるとき
- 不安定な群に名前を付けるか
- 群の名前の書き方
- 相関が目安を超えたときの扱い
- 新しい軸を選択肢に出すか

**ビューア第2版（試行3の判断後）**：

- 詳細パネル
  - 似ている作品ごとに、カテゴリ別の寄与を8区画のバーで示す。
  - 共有点にhover・focusすると、それを持つ作品を地図上で光らせる。MechanicsとAxesの両方で使い、ありふれた点で全体が光ることも隠さない。
- Mechanics
  - 選択した作品から、似ている3作品へ近傍線を引く。線の太さは元の距離で決め、2D上で遠い相手にも引く。
  - 群の領域と名前を、縮尺に応じて粗い段・細かい段で出し分ける。
  - 群のカードを用意する（共通点、割れている点、代表作、境界の作品）。
  - 確かさの低い群は薄く示すか、出さない。
- Axes
  - 規則の量×孤立度を、採用が決まった形で加える。
  - 群は色だけで示し、領域・名前は重ねない。軸の図では、近さが似かたを意味しないため。
- 選択中の作品について、カテゴリを1つ選んだときの近さで色を塗る見せ方（カテゴリ別の近さ）は、上の機能の後の候補とする。

これらはすべて既存の`neighbors.json`・`features.json`・新しい`clusters.json`から作り、ブラウザで新たな分析はしない。

### 目的と探索体験

似たルールの作品、見た目やジャンルを越えた構造的類似、時代・platformによる偏り、比較対象内で特徴的な作品を探索する。

体験の中心は「全体を見る → 選ぶ → 構造を理解する → 類似作品を見る → 2本の違いを比較する」。情報量の多さを常時表示の目的にしない。位置、類似作品、根拠付きの因果構造へ圧縮する。

### 既存星図との統合案

現在のStarとTimelineを維持し、次の操作へまとめる案とする。

```text
View:  Star / Timeline / Mechanics / Axes
Color: Image / Year / Platform / Input / None
Search
```

著者原案はSimilarity / Axesの2ビュー、初期表示Similarity、初期色Year。統合案ではMechanicsをSimilarityの表示名候補とし、当面の初期表示はStar・Imageを維持する。Mechanics選択時の初期色はYearを候補とし、ビュー別に色選択を記憶する。十分な調査範囲が揃った後に初期ビューの変更を検討する。

高度な分析・フィルタ・年代スライダー・Density表示は初期版に含めない。既存のパン・ズーム・Help・キーボード操作・一覧・公開先リンクへの導線は維持し、主操作の3要素と補助操作を区別する。

選択作品、検索、詳細を閉じた際の探索状態を引き継ぐ。ビュー切り替えは基準作品の画面内位置を保って遷移し、倍率はビュー別に記憶する。同じ倍率数値が異なる配置で同じ見え方を意味するとはみなさない。対象variantがない作品からMechanicsへ移る場合は、位置を捏造せず未配置と説明する。

### 点の単位と対象範囲

1点は調査対象のruleset/variant。大きなルール差がなければ統合し、差の判定はデータ仕様に従う。同一作品のvariantは選択時だけ細線で結ぶ。

全カタログにはツールも含まれる。メカニクス比較対象のゲーム、十分調査できたvariant、未調査、対象外を区別する。Similarityへ配置する最低条件は、[第1段階・Atlas共通チェック表](../../games/mechanics-data-plan.md#第1段階atlas共通チェック表)を満たす主要ルールprofileとする。全敵・全stageの網羅は要求しない。情報不足を特徴なしに変換して配置しない。

`Mechanics mapped: n / eligible variants` と作品単位の対応数を区別して表示する。未調査の作品はStar・Timeline・検索・一覧から参照できる。低confidenceを薄くするだけでは配置の信頼性を説明できないため、配置条件と詳細の調査状態を優先する。

### 特徴表現と距離

処理は以下とする。

```text
検証付きJSON
→ 語彙の正規化
→ 分類特徴＋条件付き関係特徴
→ カテゴリ別距離の集約
→ 高次元での近傍取得／2D射影
```

入力信号と時間的意味、入力→action、actions、衝突・interaction、役割変化、状態量とconversion、空間・時間、進行・終了、得点を使用する。固有名、ジャンル、platform、年、実装言語は距離に入れない。物理デバイスはplatformの代理特徴になり得るため、信号・意味を中心にし、採用範囲と重みを検証する。

単語の有無だけでなく「条件→効果」「状態→能力」等の正規化した関係を特徴にする。ローカルIDの文字列自体は比較に使わず、参照先の汎用分類と関係を使う。derived_patternsは初期は説明用とし、元ルールとの二重加算を避ける。

初期の具体案はカテゴリ別の集合Jaccard距離。Gower系の数値混合は次段階の候補とする。カテゴリ内を集約してから重みを付け、項目数だけで影響が増えないようにする。著者原案の重みはInput 1、Actions 1、Interactions 1.5、Role transitions 1.5、Resource conversion 1.5、Space/Time 1、Scoring 1、Progression 1であり、確定値ではない。

共通の不存在を大量の一致として数えない。未知の特徴は除外し、ペアごとの比較可能量を記録する。比較可能量が不足するペアを高類似と判定しない。既知項目が異なるペア間の距離の比較可能性と、射影へ渡せる距離行列の成立条件は試行で検証する。

### Mechanics表示と射影

UMAP等の座標は探索用。軸名を付けず、近傍候補の発見に使う。「遠い＝異なる」「空白＝未探索」「2D面積＝coverage」「cluster＝客観的ジャンル」と解釈しない。射影上の密集を元空間の密度とみなさない。

表示用座標、距離、近傍を別々に保存する。データ版、特徴量版、重み、射影手法・パラメータ、seedを保存する。改訂時は以前の配置への整列を検討し、変化と実際のメカニクス差を混同しない。

重なりは選択候補一覧や一時展開で解決する。表示の微小なずらしは分析距離に反映しない。特徴量が同一なら距離ゼロを許容し、別作品であることを保持する。

群を表示する場合は、射影上の密集からではなく元の距離から作った群だけを使い、名前には群に偏るtokenとその出現率を示す（試行3、2026-10-23計画）。群はジャンルではない。

### Axes

意味のある軸を直接表示し、Axes選択時のみX/Y選択を出す。候補はInput complexity、Action directness、Automation、Risk agency、Object transformation、Resource coupling、Spatial persistence、Temporal commitment、Score/survival coupling、Hardware dependence。

各軸に定義、算出規則、段階または値域、参照根拠、不明値処理を設ける。初期は測定仕様が確定した2〜3軸のみ。未知の値をゼロへ置かず、軸値不足として説明する。任意schema fieldの組み合わせや、エージェントの印象による連続値評価は導入しない。

### 色・点・情報表示

位置と色を独立させ、小さな凡例を表示する。年の推定・範囲、複数platformはhover/詳細で補足し、年代台帳の確実性を失わない。Inputはfamily分類が定義できてから追加する。著者原案のGame familyとHardware dependenceも、語彙・値が確定してからの候補とする。

点は原則同サイズ。通常・選択・検索/関連の強調を区別する。色だけに依存せず選択輪郭等を併用する。画像は既存の拡大時表示を利用できるが、重なりと性能を確認する。

PC hoverはタイトル、variant、年/platform、特徴最大3件。モバイルは最初のtapで選択と簡易情報を表示し、そこから詳細を開く。hover必須にせずキーボードでも選択できる。

詳細には比較が「第1段階で確認した主要ルール」であることを示し、「この作品の因果構造」「類似を支える特徴」「不確実性」「根拠へのリンク」を表示する。JSON全体は通常画面へ出さない。未検証の説明を生成して埋めない。役割変化の図は、同一個体の変化と別個体生成を区別し、各作品の調査結果から作る。

### 類似作品・比較・検索

Nearestは元の高次元距離で別ゲームを最大3本。同じゲームのvariantは別枠とし、3枠を埋め尽くさない。比較可能量不足なら件数を減らし、理由を表示する。類似理由最大3件は距離への寄与と確認済み構造に基づく。数値を出す場合は定義を説明し、類似度を確率として扱わない。

Compareを押したときだけ2本を比較する。共通と相違、variant、根拠、不明を表示する。不明な項目を相違・不存在と扱わない。終了時は元の選択・視点へ戻す。

タイトル検索は選択・画面内への移動を行い、Mechanicsでは元空間の近傍を強調する。2D上の周囲を類似作品の根拠にしない。複数variantの作品ではvariant選択を可能にし、未配置作品でも既存の詳細へ到達できる。

デスクトップ詳細は右側、モバイルは下部を候補とする。詳細を開くことで点が隠れず、閉じた際に探索位置へ戻る現在の挙動を引き継ぐ。

### 将来の分析指標

Coverage、Diversity、Density、Noveltyは初期版に実装しない。元の特徴空間で計算しても、語彙・重み・調査範囲への依存は残る。

Coverageには母集団や参照設計空間の定義が必要。DiversityとDensityはゲーム数とvariant数を区別する。Noveltyは「調査済みの過去作品との距離」であり、世界的な新規性を意味しない。仮年代、同年内順序、調査漏れによる不確実性も保存する。試行3の孤立度は年代を考慮しない調査済み作品内の近傍距離であり、Noveltyの代わりとして扱わない。

### 実装前の試行と受入条件

1. 第1段階の共通チェック表とprofile判定を照合する。初期3作品・6 variantを含む実523 variantは全slot第二読を終え、[項目別チェック](../../games/mechanics/stage1-checks.json)で全件eligible（2026-10-22）。生成器はこのチェック記録のslot判定と採用Pointerを読み、JSON検査合格だけで配置可能としない。
2. 複数の比較ペアで距離の寄与を説明できるか確認する。特定の作品群だけの射影を全体の設計空間として解釈しない。
3. UIより先に、523 variant全体の特徴・距離・近傍をオフラインで一度生成し、代表ペアの類似理由を原資料へ戻って点検する。語彙版の混在と記録の粒度差の影響（後述の検証）を確かめてから、重み・seed・パラメータ変更時の近傍と射影の変化を確認する。全敵・全stage調査はこの試行の前提にしない。
4. 固定データ版で距離・近傍・座標をオフライン生成し、既存ビューアへ追加する。
5. Star/Timeline、検索、詳細の復帰、variant選択、色凡例、未調査表示、PC/モバイル/キーボード、モーション低減、点の重なりを検証する。

説明可能な類似理由と根拠接続を優先する。UMAPの見た目のまとまりだけを成功条件にしない。

### 実装用契約案（0.2-draft）

以下は実装を始めるための暫定仕様であり、検証済みの分類・距離・閾値ではない。調査レコードと変換器の試行を先行し、採用値が変わればfeature/projection版を更新する。生成器は試行1で、ランタイム実装は試行2の判断後に作る（冒頭の「次の作業」）。

#### 第1段階調査との契約

初期profileは `stage1-core-sets-v1`。必要slotと調査範囲の正本は[第1段階・Atlas共通チェック表](../../games/mechanics-data-plan.md#第1段階atlas共通チェック表)。旧案の `core-sets-v1` は採用前の案として置き換える。これはfeature/profile仕様の変更であり、正規調査JSONのschema_version 0.1を変更した意味ではない。

距離とAxesは、この共通範囲の主要ルールだけを対象にする。全敵・全stage・全弾幕の調査を初期版の前提にしない。生成器はscopeの確認、slotごとの採用record ID/JSON Pointerとclaim、列挙または不存在の根拠をmanifestに固定する。正規JSONには範囲外の知識も保存できるが、配列全件を無条件にtoken化しない。同じprofileの作品間で範囲を狭めたり、調査量の多い作品だけ稀な例外を加算したりしない。

第1段階を全対象で実施したこと、必要slotの確認、距離比較可能、射影成功を別の状態として持つ。資料取得不能、不明、未分類の作品は未配置の理由を表示し、Star/Timeline・検索・詳細から参照できる。全対象を一巡しても全点の配置は保証しない。

#### 特徴量の変換表

以下の対象パスは共通チェック表で範囲内と確認したレコード・属性だけを採用する。分類語はメカニクス仕様のvocabulary_versionに従う。集合内の重複は除き、出現数・ソース行数・記述の長さを重みへ変換しない。各tokenに元レコードのJSON Pointerとclaim IDを保存する。

| カテゴリ | 対象パス（調査レコード内） | 生成するtokenの内容 |
| --- | --- | --- |
| Input | input.data.signals / mappings、actions.items | signal category、temporal_mode、signal category→action category。物理device名は初期距離から除外。 |
| Actions | actions.items | action category、categoryとcontinuous/automaticの確認済み組み合わせ。 |
| Interactions | interactions.data.items / object_relationships、entities.items | effectごとに、actorの各役→operation→targetの各役またはstate categoryの有向断片と、trigger category→operationの断片（2026-10-22著者判断、tokens-0.2。当初案の4要素を1語にする定義は役集合の不一致で全ペアの81%がd=1になったため変更）。継続関係はsubjectの各役→relation→objectの各役。 |
| Role transitions | role_transitions.items | remove_roles集合→add_roles集合。役割の単なる共存とは別token。 |
| Resource conversion | state_variables.items / conversions.items | state category、入力のcategory/roles→出力のcategory/roles、消費有無。可逆性は詳細用とし初期距離へ加算しない。必要条件だけの資源を変換入力へ足さない。 |
| Space/Time | space.data / time.data | gameplay_dimensions、boundary/connectivity、scrolling、camera、残留物のkind/scope、時間進行、入力依存、時間操作category/usage、timing category。renderingは表示属性のみ。usage=menuの時間操作（メニューの一時停止）はメニュー操作でplatformの代理特徴になっていたため距離に入れない（2026-10-23著者判断、tokens-0.3）。 |
| Scoring | scoring.data | 主要trigger category→score、主要modifier category。score_survival_relationは初期距離と配置条件から除外し、確認状態付きで詳細へ残す。 |
| Progression | progression.data / termination.data | structure、advancement category、difficulty directionとtarget category、termination scope/outcome/category。lifeとrunを区別。 |

初期feature profileは `stage1-core-sets-v1`。共通チェック表の8カテゴリ内に「分類」「関係」等のslotを定義し、対象パス・必要属性・有効語彙・採用レコードの範囲をmanifestへ記録する。Role transitionsのroleの複数値は辞書順に整列した集合としてtoken化する。Interactionsは2026-10-22の著者判断（tokens-0.2）で単独の役に分け、actorの役×targetの役の組だけを作る（1 entityの役は最大5で、1 variantのtoken中央値は52）。それ以上の直積は作らない。ID、原名、platform、年代、実装名はtokenへ入れない。

数値量、式、確率、cooldownの実数、自由文条件、可逆性、score_survival_relation、derived_patterns、hardware_affordancesは初期距離に入れず、詳細・比較に残す。これは量や条件が重要でないという意味ではなく、単位・条件の共通比較が未確定なためである。

条件は両側が同じruleであるという判断材料として原記述を保持する。初期tokenは関係の骨格の一致だけを示し、「条件も同一」と説明しない。後段の `condition-sets` では既知のrefs・演算子・閾値を正規化するが、自由文やexpressionを推測で構文解析して埋めない。否定は明示されたfalseやrole除去として区別し、unknownから否定tokenを作らない。

causal_relationsは構造説明の根拠に使う。interaction等をdescribesで要約した関係は再加算しない。一次ルールに対応しない独立した因果関係を距離へ入れる方式は次段階の課題とする。従って初期地図は全因果構造を網羅した比較ではない。

#### 第1段階profileと採用条件

初期版は共通チェック表の必要slotを満たしたvariantの集合を作る。「profile成立」は主要ルールの共通範囲での確認であり、ゲーム全体の全ルールを確認した意味ではない。カテゴリに次の状態を付ける。

- `known_present`：profileの必要slotを確認し、tokenが存在する。
- `known_absent`：当該slot/カテゴリの不存在・適用不能を、第1段階の共通ルール範囲内で根拠付き確認している。全敵・全stageの不存在を主張しない。
- `incomplete`：必要slotが未調査、不明、未分類、または推定のみ。

各slotに必要なclaimは初期はexplicitに限る。inferredは説明欄で推定と明示して利用できるが、距離用の不足を埋めない。セクションcoverage=confirmedだけでは採用しない。field_coverage、claim対象、調査scopeと必要属性を照合する。詳細説明用の属性が不明でも、profileで採用しない属性なら配置条件に影響しない。特にscore_survival_relation、全敵の得点量、乱数分布、可逆性の未調査だけを理由に除外しない。重要なactionの既知の効果が自由文にしかない等の記録欠落は、profile判定前に補修する。

##### 根拠の種類と確定していない値（2026-10-22著者判断）

- 資料が残らず著者の言明だけを根拠にした記録（PingPongDash、SPRINGING TREE、BOUNCY BALLS、ROBOT SWARM。根拠はsource type `author_commentary`、observation_kind `reported`）は、他の記録と同じ条件で配置に含める（著者：「配置に含める」）。実装は未確認なので、詳細に根拠の種類を表示する。
- tokenは根拠単位でも判定する。tokenを生む行のevidence_idsが推定（inferred/uncertain）のclaimだけなら、そのtokenを距離へ入れない（2026-10-22時点ではrRootageのtiming 1件）。明示claimを1件以上含む行はtokenにし、推定の部分は詳細に表示する（METEORITE（PC-6001）のVRAM state、BOOMERANG DEFENSE）。
- `(unverified)`/`(inferred)` は記録の自由文（expression・notes・boundary_scope等）にだけ書かれている。自由文は初期tokenに入らないので、ラベル自体は距離へ影響しない。同じ行の分類欄（operation・target等）は、ラベルが数量・付随する値・変数名の不確かさを述べるだけならtokenにする。ラベルが効く対象そのもの（targetの参照先）を確定できないと述べる場合だけ、そのeffect由来のtokenを外す。2026-10-22時点で外れるのはYOU HAVE ONE SHOTのshot中の敵の速さ（`interaction:time-freeze`のeffect、逆コンパイル上の受け手が`_temp_`）1件。
- 生成器は記録のschemaを変えず、token化する行と同じ行の自由文からラベルを拾い、上の規則で外したtokenと使ったtokenを、JSON Pointer・理由とともにmanifestへ書き出す。外すかどうかの判定が規則の文言だけで決まらない行は、生成器が自動で決めず一覧に出して確認する。

配置候補はresearchedのゲームvariant、参照検査に合格、8カテゴリすべてknown_presentまたはknown_absent、Actionsに1件以上の確認済み行動があるもの。synthetic_example、ツール、対象版不明でclaimの適用範囲が定まらないものは除外する。excluded理由をコードと説明で保持する。

これにより候補ペアは同じprofileで比較できる。条件を緩める場合は別profileを定義し、異なるprofileの距離・順位を同列に混ぜない。部分調査データからのペアごとの欠損除外方式は将来候補であり、初期版では実装しない。

#### 距離、順位、寄与

カテゴリgの確認済みtoken集合をA_g/B_gとする。

```text
union_g = A_g ∪ B_g
union_gが空でなければ d_g = 1 - |A_g ∩ B_g| / |union_g|
active_g = union_gが空でないカテゴリ
D(A,B) = Σ(active_g) w_g × d_g / Σ(active_g) w_g
Similarity(A,B) = 1 - D(A,B)
```

両方に特徴がないカテゴリは分子・分母へ入れない。一方だけ空ならd_g=1。activeカテゴリがない場合は距離null、比較不能。自己距離は0。距離は対称で0〜1だが、activeカテゴリの分母が変わるため三角不等式は保証しない。厳密なmetricとして扱う手法へ無条件に渡さない。

重みは上記の8カテゴリ（1 / 1 / 1.5 / 1.5 / 1.5 / 1 / 1 / 1）を暫定採用し、変更はfeature manifestに記録する。token数でカテゴリ全体の重みは増やさないが、カテゴリ内の関係数の偏りは試行で点検する。

pairに `known_weight_fraction` と `active_categories`、`active_weight`、各d_gと寄与を保存する。成立した第1段階profileではknown_weight_fraction=1。この1は必要slot内の確認範囲であり、ゲーム全体の調査率ではない。active_weightは一致の信頼度ではなく、両者に特徴が存在する比較範囲を表す。不在の多いペアを高confidenceと表示しない。

NearestはD昇順、同距離ならgame_id、variant_idの辞書順。同一gameを除き、各gameの最小距離variantを代表として最大3本にまとめる。同一gameのvariant距離は別枠。候補不足なら不足のままとする。通常UIは数値を省略し、必要時のみ距離とprofileを表示する。

#### 射影条件と配置の更新

初期UMAPはprecomputed距離、2成分、random_state=42、min_dist=0.1、n_neighbors=min(5,N−1)とする（2026-10-23著者判断。当初の試行値15より近い3作品の一致が高い。試行2の報告に比較を記録）。使用ライブラリ版、全パラメータ、候補ID順序をmanifestへ固定する。これらは見た目の正解を意味しない。

N<5または異なるgameが3本未満なら射影を実行せず、Mechanicsに `Not enough comparable variants` を表示してAxes・一覧へ誘導する。少数の試行は距離・説明の確認に使う。条件を満たしても独立した距離構造が乏しい場合は重なりを隠さず説明する。

行列は有限・対称・対角0を検査する。nullを1や平均へ置換して射影しない。射影結果に非有限座標や切断がある点は `projection_failed` とし、近傍比較可能でも未配置とする。投影済みと距離比較可能の状態を分離する。

孤立点を人工的な中央・端へ置いて類似性を捏造しない。表示の重なりは座標を保存したまま一時展開する。Axesの同点も同様に扱う。

改訂時は共有するvariantのうち特徴変更のない点を基準に、平行移動・回転・一様拡縮で旧配置へ整列する。基準点が3つ未満、非共線の基準がない場合は整列を省略して記録する。整列後の移動量を保存し、大きく動いたことをメカニクス変更と断定しない。

#### 初期Axesの定義

2026-11-05、著者の判断でAxesビューを廃止した。指標は色（Automation・Isolation）、InputのDiscreteの分割（Signal variety）、Mechanicsの一覧の並べ替え（全指標）に移した。経緯は[DESIGN.md](../../DESIGN.md#axesビューの廃止--2026-11-05)。以下は当時の記録。

2026-10-23の軸の見直し（著者判断）で、Role transformation typesは、両側に役割がある変化だけを数えるRole swapsに置き換えた。Year（カタログ項目の最初の年）を加え、Rule countを外した。Isolationは残した。経緯は[DESIGN.md](../../DESIGN.md#軸の見直し--2026-10-23)。下の表は当初の定義。

初期候補を以下の3軸に絞る。元案の主観的なInput complexityを、そのまま数値化せずSignal varietyへ言い換える。デフォルトはSignal variety × Automation。軸値は射影可能かとは独立して算出する。

| 軸 | 定義・値 | 算出条件 |
| --- | --- | --- |
| Signal variety | 共通範囲のゲーム進行中mappingが参照するsignal.categoryの異なる種類数。非負整数。 | 範囲内の機能的mappingと参照signalを列挙済み。メニュー・同義キーは加算しない。別deviceの同じ信号種類は重複除去。自動のみの確認なら0。 |
| Automation | 共通範囲のautomatic=trueのaction数 / 共通範囲の機能的action数。0〜1。 | プレイヤー・操作対象の入力行動と自動機能を同じ分割基準で列挙し、automatic真偽を確認。敵AI・メニュー・演出は除外。範囲内actionゼロ、列挙不足、automatic不明ならnull。 |
| Role transformation types | 共通範囲の主要対象について、重複除去したremove_roles→add_rolesの組み合わせ数。非負整数。 | 範囲内role_transitionsを列挙済み。根拠付き不在確認なら0。列挙不足・個体の同一性不明ならnull。全敵の変身数ではない。 |

値ごとにscope・採用record IDと根拠参照を保存し、軸名の補足に「第1段階の主要ルール」を示す。軸の必要slotだけ満たせばMechanics未配置でもAxesへ表示できる。Automationは記録粒度に依存するためデータ仕様の分割基準を固定し、試行で感度を確認する。数値の大きさを優秀さ・複雑さと解釈しない。他の候補軸は定義待ちとして選択肢へ出さない。規則の量（rule_count）と孤立度（isolation）は試行3で試作し、相関の確認と著者の判断の後に選択肢へ出すかを決める。

初期3軸は値が少数の段階に集中し、既定の2軸では523点が26か所に積み重なる（最大128点）。このため、同じ位置の点は表示時だけ小さな円・格子に並べて全点を見せ（並べ方は表示専用で保存せず、値の差ではないことを凡例で示す）、点を選ぶと同じ位置の候補一覧を出す（2026-10-23著者判断）。Axesで値が揃わない点は描画せず、件数と理由を一覧で見せる。範囲は確認済みの値から決め、全点同値ならその値を中心に余白を取る。表示範囲が版間で変わったことを記録する。選択中の軸を同じものにする操作は許容し、同点候補選択を提供する。

#### 生成データの契約

生成物は正規調査JSONからオフラインで作り、正規データを上書きしない。保存先は `work-star-map/data/atlas/`。manifest.json、variants.json、features.json、distances.json、neighbors.json、layouts.jsonに分ける。layouts.json以外は試行1で、layouts.jsonは試行2で作る。

| ファイル | 必須情報 |
| --- | --- |
| manifest | format/feature/profile/vocabulary/schema/projection版、入力ファイルのSHA-256、生成器版、対象ID順、共通調査scope・採用record ID/Pointer・slot判定とclaim、重み・slot定義、seedとパラメータ、対象数・除外理由、前版ID、整列情報、生成物hash。 |
| variants | game_id、variant_id、catalog_work_ids、対象版、第1段階の到達状態・不足理由、profile状態、mapped/comparable/axes_available、表示用年代・platformと根拠参照。 |
| features | variant→カテゴリ→token。各tokenのsource record、JSON Pointer、claim ID、explicit/inferredとdescribesによる重複対応。 |
| distances | ID順付きの対称行列、null理由、カテゴリ別距離・active範囲。ブラウザへは必要なpairだけ遅延読込する方式を候補とする。 |
| neighbors | variantごとの他game上位3件と同game別枠。相手variant、distance、profile、カテゴリ寄与、類似・相違理由と根拠参照。 |
| layouts | Mechanicsの座標とprojection status、Axesの軸ID→値・根拠・null理由。表示用の一時ずらしを正規座標へ保存しない。 |
| clusters（試行3） | 群の版、連結法・切る高さ・最小の大きさ、各段の群とメンバー（variant・game数）、特徴token（群内・全体の出現率と件数）、確かさ、代表作、境界の作品、群に入らないvariantと理由。 |

座標と距離のキーはvariant_id、作品への接続はgame_id、既存星図への接続はcatalog_work_ids。Star/Timelineはカタログ項目の点を維持し、variant点へ置換しない。複数カタログ項目の作品は詳細から公開先を選べる。対応の曖昧さは勝手に併合しない。

ブラウザはmanifest版と生成物hashが一致する組を読む。初期実装の対応版以外、参照不整合、欠損・失敗した生成物ではMechanics/Axesにエラーを出し、Star/Timelineは利用可能に保つ。異なる版の座標と近傍を混在させない。ルートmanifestの切り替えを最後に行い、生成失敗なら以前の一式を維持する。

入力調査・語彙・slot・重みの変更ではfeatures以降を再生成する。射影パラメータだけならlayoutsを再生成する。年代・画像・公開先のみなら表示属性を更新し、距離とMechanics座標を変えない。diffに追加/除外ID、状態・近傍の変化、座標移動を記録する。少量データの初期は距離の全再計算を優先し、部分更新による古い値の残存を避ける。

#### UI状態と遷移

stateはactiveView、view別camera/color、query、selectedGame/variant、compareTarget、selectionReturnSnapshot、compareReturnSnapshotを持つ。hover情報とキーボードfocusは選択とは別状態。遷移中の再操作は現在の表示状態から次の遷移へ入り、古い完了処理で新しい選択を上書きしない。

| 操作 | 保持・更新する状態 |
| --- | --- |
| タイトル検索入力 | queryのみ更新。候補を表示し、入力のたびに選択・cameraを動かさない。 |
| 検索候補の確定・点選択 | 最初の選択前の探索snapshotを保存し、選択を更新。連続選択ではsnapshotを置き換えない。queryは保持。元空間の近傍を強調。 |
| variant変更 | selectedGame、query、探索snapshotを保持しvariantを更新。旧variantの近傍は解除し再取得。 |
| View変更 | query・選択を保持、比較中なら比較を閉じる。ビュー別camera/colorを復元し、対応点がある場合だけ基準位置を合わせる。 |
| Color変更 | 色だけ更新。座標・近傍・選択・cameraは維持。 |
| Compare開始 | 現在のcameraとfocusを別snapshotへ保存。最大2variantを比較し、選択元は維持。 |
| Compare終了 | compareTargetを解除し比較前camera/focusを復元。ゲーム詳細は維持。 |
| 詳細を閉じる | 選択・比較・近傍強調を解除。最初の選択前探索snapshotへ戻る。queryは保持。ビューが変わった場合は現在ビューで復元可能な基準点を使う。 |
| 手動パン・ズーム | camera遷移を中断。選択は維持。閉じるときのsnapshotは現在の既存仕様に従い維持する。 |
| Escape | 比較中は比較終了、通常の詳細中は詳細終了、候補表示中のみなら候補を閉じる。 |

未配置作品の検索確定は現在ビューを維持し、詳細に `Not mapped in Mechanics` と理由を表示する。点のあるふりをしてcameraを移動しない。`Show in Star` / `Show in Timeline` を明示操作で提供する。複数variantなら利用可能なvariantを選べるが、自動で別ルールへすり替えない。

ゲームだけを検索確定した場合、現在の選択variantを優先し、なければdefault_variant_idを使用する。defaultは資料で標準と確認したものを登録する。標準が不明・候補複数ならvariant選択を出し、近さやID順で標準版を推定しない。

モバイルの最初のtapは選択と簡易情報、`Details`操作で詳細。空白tapは簡易情報を閉じ、現在のcameraを維持する。単なるhover終了では選択を解除しない。重なる点へのtapは候補リストを出し、最上位の点だけを選択可能にしない。

#### 色と説明の生成規則

Yearは全カタログの採用年代範囲に基づく連続色を共通に使い、ビューの切り替えや検索で色域を変えない。固定した年域と色の停止点をmanifestに記録する。年範囲は開始年で色を付け、凡例・詳細でその規則と範囲を示す。推定・改訂fallbackはhover/詳細に注記。不明年は中立灰とし、推定年を不明扱いしない。

Platformは対象variantに実際に適用するplatformを使用する。複数なら専用 `Multiple`、不明なら `Unknown` の色。色の安定した対応表を表示版ごとに保存し、項目が多いときは凡例を開いて確認できるようにする。game全体の全移植先でvariantを塗らない。

Inputはsignalを分類し、`Discrete`（press/release/hold/discrete_direction）、`Continuous`（absolute_position/relative_motion/analog_value）、`Gesture`（path/gesture/tap_frequency）、複数familyは `Mixed`、入力なし確認は `Automatic only`、不明は `Unknown`。holdの連続動作とcontinuous信号を同一視しない。未分類語がある場合はUnknownと理由を示す。

Imageは既存のpaletteを利用し、画像の有彩色不足の白と未取得の灰を区別する。Noneは共通の中立色。各色モードには現在の意味を示す凡例を設け、confidenceを色へ兼用しない。

類似理由は共有tokenとカテゴリ寄与から定型文で生成する。正の共有tokenがあるカテゴリのみ候補にし、重み付き共有度、固定カテゴリ順、token順で最大3件を決める。共通の不存在を「共通メカニクス」にしない。条件・数量を採用していないtokenは「関係の骨格が共通」と説明し、完全同一と書かない。

相違は片側だけの確認済みtoken、未知は調査状態で別表示する。Compareで未知をDistinctへ入れない。因果図・説明文の各要素から原レコードと根拠へ到達可能にする。未検証の例示作品名や著者意図を自由生成しない。局所の距離寄与を、UMAP座標そのものの説明と混同しない。

#### 調査範囲・性能・アクセシビリティ

補助情報に固定した調査対象game数、第1段階の到達状態別game数、判明したvariant数、profile成立数、射影成功数、除外理由を表示する。未調査作品はvariant数自体が不明なので、全カタログgame数をeligible variantの分母へ使わない。年代/platform別の調査対応表を折りたたんで示し、コードが読める時代・機種への偏りを確認できるようにする。複数platformの作品は重複計上規則を注記する。

初期性能の検証対象は最大2,000variant、PC 1440px、モバイル390px/320px。これはサポート上限の実測ではなく試験規模。距離計算・射影はブラウザで行わない。全点を毎フレームDOM化せず、画面内のみ描画し、画像読込を可視範囲に限定する。密集時は選択・hover以外のラベルを省略する。

試験環境を固定し、継続パンのフレーム間隔p95が33ms以内、選択から詳細の表示までp95が200ms以内（既読ローカルデータ、遷移アニメーション時間は別）を暫定目標にする。未達なら画像・ラベル量を減らし、結果と条件を記録する。巨大なpairデータの全読込を初期表示の条件にしない。

検索・一覧・variant選択・Nearestからキーボードで全点に到達できるようにする。canvasだけで操作対象を隠さず、選択情報をDOMと適切な読み上げで提示する。詳細/Compare終了時は起点のfocusへ戻す。色以外に輪郭とテキストを使い、モーション低減では即時切替。Helpの既存キーを重複させず、新規ショートカットは実装時に一覧へ登録する。

#### 検証用固定例と受入条件

以下を人工データで検査する。synthetic_exampleはテスト専用入口でだけ許し、本番生成のresearched限定を解除しない。

| ケース | 期待する結果 |
| --- | --- |
| 同じprofileの同一特徴集合 | 距離0。異なるIDでも一致し、同じgameのvariantはNearest別枠。 |
| カテゴリ内の集合 {a,b} と {b,c} | 当該カテゴリの距離2/3。重複token追加で値は変わらない。 |
| 片側だけ既知の空集合 | 当該カテゴリの距離1。両側空は分母へ入れない。 |
| 未知の集合・必要slot未確認 | known_absentへ変換せず、profile候補から除外。全対象一巡の状態と混同しない。 |
| 全stage・全敵の詳細またはscore_survival_relationだけ未調査 | 共通チェック表が成立していれば配置可能。詳細の不足は表示に残る。 |
| 範囲外の敵AI・例外・詳細だけを追加 | stage1 profileの特徴・距離・Axesは変わらない。 |
| 移動等の既知の効果が自由文だけでeffectsは空 | 必要slotの確認済みとせず記録補修へ戻す。 |
| action/role等のローカルIDだけ変更 | 特徴・距離・順位が変わらない。 |
| platform/年/原名/画像だけ変更 | 距離・Mechanics座標が変わらない。 |
| role追加と除去の向きが逆 | 異なるtoken。単なる役割共存とも区別。 |
| effectとそのdescribes要約 | 二重の独立特徴として加算しない。 |
| Axes未知・自動行動ゼロ確認 | 前者はnull/未配置、後者のAutomationは0。 |
| variant数・色・検索・比較の変更 | 前述の状態遷移表に従いcameraとfocusを復元。 |
| 生成物の版/hash不一致・射影失敗 | 新ビューに理由を表示し、既存Star/Timelineへ影響を広げない。 |

構造検査はJSON、参照、根拠targets、語彙、manifest/hash、行列対称性・値域、近傍のgame重複除去、軸算出。ブラウザ検査はPC/モバイル、密集点、未配置、キーボード、選択の連鎖・途中切替・閉じる・モーション低減を含む。

記録ごとのvocabulary_versionは混在する（2026-10-22時点で0.2が471、0.3が39、0.1が13記録）。0.3で追加した値（役source/force_field/shield/breaker、関係linked_to/follows、state分類force/load、修飾visibility）は0.3で再確認した記録にしか現れないため、同じ構造が版の違いで別tokenや欠落になっていないかを試行で点検する。対策（追加値を上位の値へ寄せて比較する、該当記録を再確認する等）は点検結果を見て決め、manifestに記録する。

記録の粒度も作品により大きく違う（主要な行の数は中央値約22、最大93）。集合Jaccardは粗い記録どうしを近く出しやすいので、行数の少ない記録どうしの近傍が類似理由で説明できるかを点検する。

試行で代表ペアの共有・相違理由を原資料へ戻って点検する。重みを±20%変えた場合の上位3近傍の重なり、複数seedでの元空間近傍と2D近傍の一致率を報告する。数値の合格閾値は代表データの試行後に決め、恣意的な閾値で正しさを主張しない。

### 参考

- [既存星図の仕様](../../README.md)と[設計判断](../../DESIGN.md)。
- [UMAPのパラメータ](https://umap-learn.readthedocs.io/en/latest/parameters.html)：局所・全体構造と射影パラメータ。
- [UMAPによるクラスタリング](https://umap-learn.readthedocs.io/en/latest/clustering.html)：射影の密集・分離の解釈上の限界。


## Atlas 試行1の報告：特徴・距離・近傍

2026-10-22。[拡張案](#aba-games-atlas-ビューア拡張案)の「次の作業」試行1の報告。`stage1-core-sets-v1` profileで実523 variantの特徴token・距離・近傍をオフライン生成した。射影・Axes・UIは含めない。確認事項はすべて著者判断済み（2026-10-22、末尾「著者に判断を仰ぐ事項」）。

この報告はKBから派生したビューアの作業記録であり、個別ゲームのメカニクスを確定する資料ではない。以下、「事実」は生成物と記録から数えた値、「解釈」はエージェントの読み、「未確定」は決まっていない点を示す。

### 経過

1. 初回生成（feature版 `tokens-0.1`）で、Interactionsの役集合をまるごと1語にする定義では、最も重いカテゴリがほぼ一律の罰点になることが分かった。また、チェック記録のID取り違えで2件が除外された。
2. 著者判断（2026-10-22）：
   - **Interactionsのtoken定義を案(d)へ変更する。** 役集合を単独の役に分け、actor・trigger・operation・targetの組を2つの骨格の断片（`actor役|operation|target`、`trigger|operation`）に分ける。feature版を `tokens-0.2` に上げた。
   - **チェック記録のID取り違えを修正する。** BREED CとCATAPULTの該当slotを原資料で再確認してから、[項目別チェック](../../games/mechanics/stage1-checks.json)のrecord_idsを直した。
   - **別game_idの移植版（Noiz・Noiz2）はregistryの区分のまま扱う。**
3. 以下の数値は、判断を反映した `tokens-0.2` の生成物によるもの。初回の値は「初回（tokens-0.1）との比較」にまとめた。その後、試行2の著者判断（2026-10-23）でメニューの一時停止をtokenから外し（`tokens-0.3`）、4作品のactionを記録側で分割した。現在の生成物はtokens-0.3で、変化は[試行2の報告](#試行2判断の反映2026-10-23)に記録した。

重み・profile・他カテゴリのtoken定義は、案から変えていない。

### 試行1：生成物と再現

```sh
python3 work-star-map/scripts/build-atlas.py      # data/atlas/ の5ファイルを生成（標準ライブラリのみ、数秒）
python3 work-star-map/tests/atlas-build.py        # 人工データの固定例と生成物の構造検査
python3 work-star-map/scripts/analyze-atlas.py    # この報告の集計（カテゴリ別・語彙版・粒度・重み±20%）
```

- `work-star-map/data/atlas/`：manifest.json、variants.json、features.json、distances.json、neighbors.json（計約20MB）。同じ入力から2回生成して出力が一致すること（決定的）を確認した。ビューアはまだ読まない。
- 入力：正規調査JSON 523件、項目別チェック、[語彙](../../games/mechanics/vocabulary.json)、registry、schema、`data/works.json`。全523件で、記録の実hashとチェック記録の`record_sha256`が一致した。正規調査JSONは書き換えていない。
- 参照検査は[scripts/check-game-mechanics.py](../../scripts/check-game-mechanics.py)の`validate`を各記録に適用した（全件合格）。
- 生成物・変更はコミットしていない。

### 生成数・配置候補（事実）

| 項目 | 数 |
| --- | --- |
| variant（チェック記録の全件） | 523（509 game） |
| 配置候補（8カテゴリがknown_present/known_absent、Actionsに確認済み行動、参照検査合格） | **523**（509 game） |
| 除外 | 0 |
| 著者の言明だけの記録（PingPongDash、SPRINGING TREE、BOUNCY BALLS、ROBOT SWARM） | 4件とも配置候補（2026-10-22著者判断どおり）。variants.jsonの`author_statement_only`で区別 |

#### チェック記録の修正（2026-10-22、著者指示）

| variant | slot | 修正前 | 修正後 | 原資料での再確認 |
| --- | --- | --- | --- | --- |
| BREED C `web-d9eee26c-standard` | main_interactions | `small-group-penalty`（同じ記録の得点eventのID） | `small-group-press` | main.js：つながりが4未満のtapで`addScore(-tec)`と`addGrid()`を2回、盤外のtapでも`addGrid()`を2回呼ぶ。記録の行の内容と一致した。 |
| CATAPULT `web-b1bc7390-standard` | same_instance_changes | `bar-passed`（同じ記録のstate変数のID） | `bar-reward-spent` | main.js：barは通過で1回だけ`passedCount*10`を加点して`isPassed`になり、ballが乗ったときも`isPassed`になる。記録の役変化（`target`を失う）と一致した。 |

両slotの`reason`末尾に、修正と再確認の記録を追記した。記録本体は変えていないので、`record_sha256`はそのまま。修正後、メカニクス検査（524記録）は合格した。チェック記録のhashを固定していたのはAtlasのmanifestだけで、これは再生成した。

### 根拠規則で外したtoken（manifestの`tokens_excluded`・`label_rows`と同じ）

| 規則 | 対象 | 外したtoken |
| --- | --- | --- |
| 行の根拠が推定claimだけ | rRootage GW `/time/data/timing_dependencies/0`（claim c32 inferred） | `timing=duration` |
| 自由文のラベルが効く対象そのものを確定できない（著者判断2026-10-22） | YOU HAVE ONE SHOT `/interactions/data/items/4/effects/0`（time-freeze、受け手が`_temp_`） | この効果から出る`interaction=projectile\|modify_state\|state:speed`、`interaction=weapon\|modify_state\|state:speed`、`trigger_op=timeout\|modify_state` |
| 分類値がnull（未知値はtoken化しない） | lineart persistence scope、difficulty direction（UD CAVE、HEAD RUSH、Suzuri、Comraid、METEORITE） | 6 token |

- 拡張案が挙げた件数（rRootageのtiming 1行、YOU HAVE ONE SHOT 1効果）と一致した。METEORITE（PC-6001）のVRAM stateとBOOMERANG DEFENSEは、明示claimを含むため残った。
- 自由文のラベルは、REV GRAV・VISITAN・YOU HAVE ONE SHOTのactionの効果式、rRootage PSYのnotes、REV GRAVのboundary_scopeにある。外したのは上の1効果だけ。
  - rRootage PSYのnotes（意図・発生頻度が未確認）とREV GRAVのboundary_scope（流れた物体が循環するかが未確認）は、2026-10-22の判断（外すのは1件だけ）に合わせて、生成器の判断表に保持と明記した。
  - actionの効果式にあるラベルは、action tokenが効果を使わないので、規則の文言どおり保持した。
  - 判断表にない新しいラベルが現れたら、生成器は止まる。
- 分類値nullの6件は、方向が「対象ごとに異なる」「run中に変わるか不明」等と書かれた行で、未知値として外した。各variantのProgression/Space-Timeには他のtokenが残るので、配置は維持した（問3）。

### 実装上の解釈（案の変換表を具体化した箇所）

案の文言で決まらず、エージェントが選んだ実装。いずれもmanifestの`token_definitions`に記録した。

1. **record_idsが空のslot**は、選択Pointerの配列全体を採用した。空でない場合は、配列の全IDと一致することを検査する。
2. **confirmedで配列が空**のslot（変換3件、得点修飾1件）は、known_absentとして扱った。
3. **行に`evidence_ids`がない**場合は、その行または祖先をtargetsに含むclaimを根拠とした（12 variant・21箇所：T PUNCH、MORTAR、GRAVELER等のtiming/penalty行。いずれも明示claim）。
4. **Interactions（tokens-0.2）**：1つの効果から、actorの各役×targetの各役について`interaction=<actor役>|<operation>|<target>`を作り、別に`trigger_op=<trigger>|<operation>`を1つ作る。
   - 役のないentityは`{}`、actorがnullは`none`、stateはその分類（`state:score`等）にした。
   - effectsが空のinteraction（主にゲーム終了につながる衝突）はoperationを`-`とし、targetにはinteraction自体のtargetを使った。
   - 継続関係も、役ごとに`relation=<subject役>|<relation>|<object役>`とした。
5. **entityの役**は、記録上の`roles`をそのまま使い、役変化で付く役は反映しない（初回の試算で、含めても近傍はほぼ変わらなかった）。
6. **同じ種類の要約**（interactionを要約するinteraction等）は加算しない。実データに該当はない。**カテゴリをまたぐ要約**（scoring eventがinteractionを要約するもの409件、conversionが要約するもの320件）は、案の表がScoring/Resource conversionを別カテゴリと定めているので残した（問1）。
7. メニューのpause（`time_manipulation=pause|menu`、28 variant）は、案の表（時間操作category/usage）どおり含めた。終了しない損失は`penalty=continues:<scope>`とした。
8. slotごとの判定（採用Pointer・record_ids・claim・scope）は、manifestではなくfeatures.jsonの各variantに置いた（manifestを軽く保つため）。

### カテゴリ別の働き（事実と解釈）

| カテゴリ（重み） | 異なるtoken数 | 全ペアでd=1の割合 | 上位3近傍でd=1の割合 | 上位3近傍のd中央値 |
| --- | --- | --- | --- | --- |
| Input (1) | 91 | 0.21 | 0.03 | 0.50 |
| Actions (1) | 62 | 0.30 | 0.06 | 0.50 |
| Interactions (1.5) | 1,083 | 0.10 | 0.03 | 0.81 |
| Role transitions (1.5) | 103 | 0.98（356件は空） | 0.69 | 1.00 |
| Resource conversion (1.5) | 393 | 0.00 | 0.00 | 0.50 |
| Space/Time (1) | 49 | 0.00 | 0.00 | 0.30 |
| Scoring (1) | 17 | 0.60 | 0.14 | 0.50 |
| Progression (1) | 77 | 0.15 | 0.03 | 0.50 |

1 variantのtoken数は中央値52（最小20、最大203）。距離は、全ペアの中央値0.773、最近傍の中央値0.467（最小0、最大0.745）。他game間でD=0となるのは、Noiz Palm/JavaとNoiz2 Java/PocketCosmoの2組だけ（registryの区分どおり別gameとして扱う、著者判断）。3位と4位が同距離の作品は1件。

解釈：

- Interactionsは近傍の判定に効くようになった。ただし、上位3近傍の組で共有されるInteractions断片の内訳は、`trigger_op` 42%、actorが`none`（世界側の処理）19%、それ以外（誰が誰に何をするか）39%。`trigger_op`は語の種類が少なく一致しやすい。actor=noneの断片には、時計で物を出す・動かす・画面外で消すといった後始末の処理が多い（全Interactions tokenの16%）。代表ペアの照合で、後始末の一致が遊びの違う組を近づける例を確認した（HOARD SPOUT↔PHASERUN、後述）。対策が要るかどうかは、試行2の近傍・射影と合わせて判断材料を出す（問5）。
- Space/Timeの上位token（`time=realtime` 516件、`input_dependency=independent` 509件、`dimensions=2d` 501件）は、ほぼ全作に共通する。共通の不存在ではなく存在の一致なので規則には反しないが、汎用的な一致が近さを底上げする。
- Role transitionsは356件が空で、片側だけにあればd=1（重み1.5）になる。役変化を持つ作品と持たない作品を強く分ける。案どおりの働き。

### 語彙版の混在

事実：

- 候補523件の内訳は、0.2が471、0.3が39、0.1が13。
- 0.3だけで使える値がtokenに現れた記録は29件（137 token）。内容は、関係`linked_to`/`follows`、役`source`/`force_field`/`shield`/`breaker`、state`force`/`load`、修飾`visibility`。
- 0.3の記録の上位3近傍のうち同じ0.3は9/117＝0.077で、基準率0.073とほぼ同じ。版による寄り集まりは見られない。
- 29件から0.3だけの値を除いて（その役から出る断片、関係・state・修飾のtokenを除く）近傍を再計算すると、上位3の一致率は平均0.908で、22件は不変だった。入れ替わったのは7件（IN TOW、RING BLAST、D LASER、HOLES、NS CLIMB、DARK CAVE、MAKE MAZE）で、それぞれ1本。
- 0.1の13件は、上位3近傍の30.8%が0.1どうし（基準率2.3%。tokens-0.1では20.5%）。偏りはspringcar・lineart・piyopoyon（同じ共通ライブラリの作品群）と、SPRINGING・IN AND OUT・GRAVITY BOMBの組に集中する。0.1の記録は、0.2で加えたstate分類（orientation/mode/level/configuration）を1件も使わない。
- 0.2の記録に、0.3の値を使うべき構造が別の値で記録されている可能性は、記録を読み直さないと判定できない（未確定）。pendingの分類は全記録で0件だった。

解釈：

- 0.3の追加値の影響は、小さく局所的。
- 0.1の偏りは、語彙版と同じ調査バッチ・共通ライブラリが重なっているので、原因を分離できない。tokens-0.2で偏りが強まったのは、同じライブラリの作品が同じ後始末の断片を共有しやすいためと考えられる（未検証）。
- 対策は選んでいない（問2）。

### 記録の粒度差

事実：

- tokenを生んだ行の数は、中央値35（最大125）。拡張案の「主要な行の数（中央値約22、最大93）」とは数え方が違う（ここではmapping・state変数・各effectを含む）。
- 最近傍距離との順位相関は、token数で0.102、行数で0.011。最近傍距離の中央値は、token数が下位1/4の記録で0.444、上位1/4で0.484。
- token数が下位1/4の記録の上位3近傍のうち、64%は同じく下位1/4（基準25%）。

解釈：集合Jaccardは、粗い記録を一律に近く出してはいない。ただし、粗い記録どうしを互いの近傍に選びやすい。代表ペアの照合（LONG EDGE WINS↔MAGNETIC ACTION）では、小さい記録どうしの近さは汎用的なtoken（方向キー、固定画面、stage制）で説明され、遊びの中身の類似ではなかった。

### 代表ペアの照合（原資料に戻った確認）

各組について、共有tokenと主な相違を記録のPointerから原資料と照合した。原資料は、`sources/mechanics-stage1-survey.json`・`sources/mechanics-evidence.json`に保存されたコード、または著者の言明を引用したREADME。Dとdは、tokens-0.2の値（括弧内はtokens-0.1）。

| 組 | 種類 | D | Interactionsのd | 共有の理由（上位） | 照合結果 |
| --- | --- | --- | --- | --- | --- |
| WallAll ↔ SKI GAME | 近い・行数の少ない記録 | 0.173（0.243） | 0.50（0.88） | マウス位置で移動、時間経過で毎回加点、速度の上昇、衝突でrun終了、固定画面 | 両作ともコードどおり。WallAllは毎frame`score++`、壁の速度は`5+score/100`。SKI GAMEはscroll 1段ごとに`score++`、`scrollVel+=0.001`。tokens-0.1では、同じ働きの壁が`{hazard}`と`{hazard+obstacle}`で一致しなかったが、tokens-0.2では`hazard`が共有になった。 |
| PAKU PAKU ↔ THUNDER | 中距離・0.1と0.3の記録 | 0.369（0.406） | 0.57（0.80） | tapで向き反転・自動移動、回収で倍率付き加点、危険化する役、衝突で終了、横一列の移動 | THUNDERのコードと一致（`input.isJustPressed`で`vx*=-1`、星の回収で`addScore(multiplier)`と`multiplier++`、稲妻は`isActive`で当たり判定）。構造的に意味のある近さ。 |
| LONG EDGE WINS ↔ MAGNETIC ACTION | 行数の少ない記録どうし | 0.376（0.384） | 0.80（0.83） | 方向キーで連続移動、固定画面、stage制、衝突でrun終了 | 共有tokenはコードどおり。ただし遊びは「長辺側で当たって吸収」と「収束してくる敵を避ける」で大きく違い、近さは汎用的なtokenから来る。Scoringは両方空なので比較から除外（規則どおり）。tokens-0.2でもほとんど動かない。 |
| BOUNCY BALLS ↔ DIE IN EXTENDING | 著者の言明だけの記録 | 0.383（0.409） | 0.83（1.00） | 方向キー移動、残機制（runは継続）、回収で加点、時間で難度上昇、出現後に危険になる役変化 | BOUNCY BALLSは著者の言明（READMEの引用）と一致。DIE IN EXTENDINGはコード（弾は出現30 frame後に当たり判定、`difficulty`が時間で増え被弾で減る、`left`の残機）と一致。DIE IN EXTENDINGの弾は基本の役が空`{}`で、役変化で`hazard`が付くので、接触の断片は一致しないまま。 |
| LEVITATION ↔ FRACAVE | tokens-0.2で新たに最近傍になった組 | 0.443 | 0.33 | 流れてくる地形に当たって跳ね返り、そのたびに加点・速度変更・位置変更、画面外で終了 | 両作のコードと一致（LEVITATIONは足場に乗ると`addScore(multiplier)`と`vel.y*=-1.5`、FRACAVEは壁に当たると反射して`addScore(1)`）。妥当な近さ。共有の一部（新しい地形を出す、画面外の地形を消す）は後始末の処理。 |
| HOARD SPOUT ↔ PHASERUN | tokens-0.2で新たに最近傍になった組 | 0.538 | 0.42 | 時計で回収物・危険物を出す、動かす、時間切れ・画面外で消す、時間・向き・大きさのstate更新 | 共有のほとんどは、actorが`none`の世界側の処理と`trigger_op`だった。HOARD SPOUTの記録は、自機との接触もactorをnullにしている。遊び（同色の火花を吸って大きくなる／位相を切り替えて障害物を抜けコインを取る）は違う。**部分一致による見かけの近さの例。** |
| The Kibasen ↔ inoutcar 他 | 最も孤立した作品 | 0.745 | — | 共有は弱い | 上位3（inoutcar、CHARGE SEVEN、rRootage）はどれも0.75前後で、近傍と呼べる距離ではない。孤立を「異なる」と読む根拠ではなく、比較に使える作品が少ないことを示す。 |
| GROWTH ↔ CONSOMATON | 遠い | 0.987 | 1.00 | `time=realtime`と`input_dependency=independent`だけ | 片や、holdの間だけ大きくなりながら自動で横へ進む1Dのアクション（記録のaction効果式）。片や、3×3の書き換え規則を書くパズル（READMEの要約）。遠さは妥当。 |

解釈：

- 共有の理由は、どの組でも原資料と一致した。誤った共有は見つからなかった。
- tokens-0.2では、構造が共通と確かめた組が近づき、遊びが違うと確かめた組はほぼ動かなかった。
- 一方で、後始末の処理の一致で近づく組も出た（HOARD SPOUT↔PHASERUN）。tokens-0.2で最近傍1位が初回の上位3の外から入れ替わったのは、15件。

### 重みを±20%変えたときの上位3近傍の重なり

各カテゴリの重みを1つずつ0.8倍・1.2倍にし、他game上位3本の集合を比べた（523件の平均）。

| カテゴリ | ×0.8 平均一致 / 集合不変 | ×1.2 平均一致 / 集合不変 |
| --- | --- | --- |
| Input | 0.941 / 0.822 | 0.932 / 0.797 |
| Actions | 0.929 / 0.792 | 0.938 / 0.816 |
| Interactions | 0.951 / 0.855 | 0.960 / 0.885 |
| Role transitions | 0.967 / 0.904 | 0.971 / 0.916 |
| Resource conversion | 0.944 / 0.832 | 0.948 / 0.845 |
| Space/Time | 0.957 / 0.876 | 0.958 / 0.874 |
| Scoring | 0.912 / 0.742 | 0.936 / 0.811 |
| Progression | 0.936 / 0.811 | 0.939 / 0.820 |

解釈：

- 平均一致は0.91〜0.97で、どのカテゴリも1本程度の入れ替わりにとどまる。
- tokens-0.1ではInteractionsの重みを動かしても近傍がほとんど変わらなかった（一律d≈1のため）。tokens-0.2では、他のカテゴリと同程度に効くようになった。
- 合格閾値は、案どおり決めていない。

### 初回（tokens-0.1）との比較

| 指標 | tokens-0.1 | tokens-0.2 |
| --- | --- | --- |
| 配置候補 | 521（チェック記録修正前） | 523 |
| Interactionsの異なるtoken数 | 1,906 | 1,083 |
| Interactionsのd=1（全ペア / 上位3） | 0.81 / 0.44 | 0.10 / 0.03 |
| 最近傍距離の中央値 | 0.492 | 0.467 |
| Interactionsの重み±20%での集合不変率 | 0.92〜0.93 | 0.86〜0.89 |

tokens-0.1の時点で、役集合の扱いについて(a)〜(d)の4案を作業用に試算した。

- (a) `target`を役集合から除く：d=1は全ペア0.79で、ほとんど効かない。
- (b) 役を1つずつに分ける：0.62。
- (c) 役変化で付く役を含める：0.81で、ほとんど効かない。
- (d) (b)に加え、2つの断片に分ける：0.10。採用。

### 試行1：著者に判断を仰ぐ事項

1. **カテゴリをまたぐ要約**：得点event・変換がinteractionを要約する場合も、ScoringとResource conversionに別tokenとして入れる現行の扱いでよいか。→ **著者判断（2026-10-22）：現行のまま（案A）。** 試算では、要約の行を外すと69 variantのScoringが空になり（不存在の捏造）、Interactionsから加点の断片を外しても上位3近傍の入れ替えは5%程度だった。
2. **語彙版の対策**：0.3の追加値の影響は、29件中7件で1本ずつ入れ替わる程度。現状のまま（manifestに記録）とするか、追加値を寄せた比較を採るか、0.1/0.2記録の再確認をするか。0.1の偏りは、調査バッチ・共通ライブラリと分離できていない。→ **著者判断（2026-10-22）：現状のまま（案A）。** 補足の試算：jsgame256の作品群は0.2の記録でも上位3近傍の89%が同じ作品群で、0.1の偏りの主因は語彙版より作品群の構造の類似と読める。html5/mglの作品群の0.1の偏りは、版とバッチの癖を区別できない（未確定）。
3. **分類値がnullの行**：difficulty direction等がnullの6行を外し、配置を維持した扱いでよいか。→ **著者判断（2026-10-22）：現行のまま（案A）。** 6行を原資料で再分類する案（HEAD RUSH・METEORITEのcycle候補、UD CAVEの行分割、Suzuriの開始時設定の扱い、Comraidの方向、lineartのscope）は採らなかった。
4. **生成物のサイズ**：計約20MB。生成物をリポジトリに入れるか、生成手順だけを残すか。→ **著者判断（2026-10-22）：リポジトリに入れる。**
5. **後始末の断片**（新しい観察、急ぎではない）：Interactionsの共有のうち`trigger_op`とactor=noneの断片が6割を占め、遊びの違う組を近づける例がある。いまは定義を変えず、試行2で近傍と射影を見てから対策の要否を判断する、という順でよいか。→ **著者判断（2026-10-22）：その順でよい**（試行2の報告で判断材料を出す）。

以上で試行1の確認事項はすべて決まった（2026-10-22）。tokens-0.2の生成物を試行1の結果とし、試行2（射影・Axes）へ進む。

### 試行1：ファイル

- 生成器：[scripts/build-atlas.py](../../scripts/build-atlas.py)（generator 0.2.0-trial1、feature `stage1-core-sets-v1/tokens-0.2`）
- 検査：[tests/atlas-build.py](../../tests/atlas-build.py)。案の固定例のうち、UI・Axes以外を検査する。
  - 同一特徴なら距離0。{a,b}と{b,c}で2/3。片側が空なら1、両側が空なら分母に入れない。
  - 未確認slotは除外。詳細だけの未調査なら配置可。範囲外の追加では変わらない。効果が自由文だけなら補修へ戻す。
  - ローカルIDやメタデータの変更では変わらない。役変化の向きを区別する。describesを二重に数えない。
  - 根拠規則、ラベル判断、チェック記録のID不一致。
  - 生成物の対称性・値域・対角0、近傍のgame重複除去、tokenの根拠Pointer。
- 集計：[scripts/analyze-atlas.py](../../scripts/analyze-atlas.py)
- 生成物：`data/atlas/`


## Atlas 試行2の報告：射影とAxes

2026-10-22。[拡張案](#aba-games-atlas-ビューア拡張案)の「次の作業」試行2の報告。[試行1](#atlas-試行1の報告特徴距離近傍)の結果（feature版 `stage1-core-sets-v1/tokens-0.2`、523 variant）からMechanicsの2D射影（UMAP）と初期Axesの値を作り、`layouts.json` に保存した。ビューアのUI変更は含めない。確認事項はすべて著者判断済み（2026-10-23、末尾「著者に判断を仰ぐ事項」と「判断の反映」）。本文の数値のうち、射影・platform・後始末の断片の節は判断前（tokens-0.2、n_neighbors=15）の値で、判断後の値は「判断の反映」にまとめた。

この報告はKBから派生したビューアの作業記録であり、個別ゲームのメカニクスを確定する資料ではない。「事実」は生成物から数えた値、「解釈」はエージェントの読み、「未確定」は決まっていない点を示す。

### 試行2：生成物と再現

```sh
python3 work-star-map/scripts/build-atlas.py          # 特徴・距離・近傍（試行1）。古いlayouts.jsonは消す
UV_CACHE_DIR=<書き込める場所> uv run --no-project --python 3.12 \
  --with umap-learn==0.5.7 --with numpy==2.0.2 --with scipy==1.14.1 --with scikit-learn==1.5.2 \
  --with numba==0.60.0 --with llvmlite==0.43.0 --with pynndescent==0.5.13 \
  --with joblib==1.4.2 --with threadpoolctl==3.5.0 --with tqdm==4.66.5 \
  python work-star-map/scripts/build-atlas-layout.py   # 射影とAxes → layouts.json、manifestへ追記
python3 work-star-map/tests/atlas-build.py            # 固定例・生成物・layoutsの検査
```

- 外部moduleは、2026-10-22の著者許可どおり`uv`で版を固定して実行した。projectのPythonには何もインストールしていない。使った版はmanifestの`projection.packages`に記録した。
- 同じ入力から2回生成して、`layouts.json`が一致することを確認した（決定的）。
- `build-atlas.py`は、特徴を作り直すときに古い`layouts.json`を消す。古い座標が新しい距離と組になることはない（案：配置の更新）。
- 生成物・変更はコミットしていない。生成物はリポジトリに入れる方針（試行1の著者判断）。

### Mechanicsの射影（事実）

- 行列の検査：有限・対称・対角0・値域0〜1をすべて満たした。nullの置き換えはしていない。
- 条件（N≥5、異なるgame≥3）を満たし、523件すべてが`projected`。`projection_failed`は0件、同じ座標の重なりも0件。
- パラメータ：precomputed距離、2成分、n_neighbors=15、min_dist=0.1、random_state=42（案の試行値）。
- 警告：「random_stateを指定したので並列化しない」「precomputedなのでinverse_transformは使えない」の2つだけ。グラフの切断の警告は出なかった。

#### seedを変えたときの近傍の一致

元の距離空間でのk近傍（他variant）と、2D上のユークリッド距離でのk近傍が、平均でどれだけ一致するか。無作為に選んだ場合の一致は、k=10で0.019。

| seed | k=3 | k=10 | k=15 | trustworthiness（k=15） | seed 42との2D近傍の一致（k=10） |
| --- | --- | --- | --- | --- | --- |
| 42（採用） | 0.287 | 0.345 | 0.356 | 0.843 | 1.000 |
| 0 | 0.309 | 0.353 | 0.366 | 0.851 | 0.613 |
| 1 | 0.298 | 0.349 | 0.363 | 0.849 | 0.491 |
| 2 | 0.305 | 0.347 | 0.361 | 0.845 | 0.447 |
| 3 | 0.304 | 0.352 | 0.365 | 0.845 | 0.535 |

#### パラメータを変えたとき（seed 42）

| n_neighbors | min_dist | k=3 | k=10 |
| --- | --- | --- | --- |
| 5 | 0.1 | 0.414 | 0.366 |
| **15** | **0.1** | **0.287** | **0.345** |
| 30 | 0.1 | 0.239 | 0.305 |
| 50 | 0.1 | 0.222 | 0.290 |
| 15 | 0.0 | 0.328 | 0.357 |
| 15 | 0.5 | 0.184 | 0.269 |

解釈：

- 2D上で近い10作品のうち、元の距離でも近い10作品に入るのは約3.5本。無作為の約18倍だが、多くは入れ替わる。
- seedを変えると、射影の品質（一致率・trustworthiness）はほぼ同じなのに、どの作品が2D上で隣り合うかは半分ほど入れ替わる。
- このため、案のとおり「2D上の周囲」を類似作品の根拠にしてはいけない。Nearestと類似理由は、元の距離（neighbors.json）から出す必要がある。
- n_neighborsを小さく、min_distを0にすると、局所の一致は上がる。合格閾値は案どおり決めていない（問1）。

#### 全体の形とplatformの偏り

射影は、はっきりした島に分かれない1つの大きなまとまりだった（作業用に描画して確認した。画像は保存していない）。Windows作品が上端に集まっている。距離にplatformは入れていないので、元の距離空間で確かめた。

| platform（対象版） | 件数 | 上位3近傍が同じplatformの割合 | 無作為の場合 |
| --- | --- | --- | --- |
| Windows | 28 | 0.64 | 0.05 |
| Flash | 113 | 0.60 | 0.21 |
| Browser | 327 | 0.93 | 0.62 |

Windows作品が他のplatformより多く持つtokenは次のとおり（括弧はWindows 28件中の件数 / その他495件中の件数）。

- `time_manipulation=pause|menu`（22 / 6）
- `termination=run|failure|resource_depleted`（24 / 89）
- `action=attack|continuous=true|automatic=false`（21 / 36）
- `time_manipulation=slow|mechanic`（15 / 4）
- `advancement=survival_time`（12 / 15）

解釈：

- メニューのpauseはWindows作品にほぼ限られ、platformの代理特徴になっている。ただし、このtokenを外して計算し直しても、Windows作品の同platform率は0.64→0.62で、上位3近傍はWindows作品でも95%が変わらなかった。
- Windows作品の集まりは、主に実際のメカニクス（連続攻撃、残機制、ゲーム内の減速など、Windows期の長編シューティングの構造）による。
- 「時代・platformによる偏り」を見せるという探索目的には合うが、偏りの原因がメカニクスか記録の書き方かは、tokenごとに確かめる必要がある（問4）。

### 初期Axes（事実）

案の3軸を、Mechanicsの配置とは独立に算出した。値ごとに、scope（第1段階の主要ルール）・根拠Pointer・null理由を`layouts.json`に保存した。算出は標準ライブラリ側の生成器（`axes_for`）で行う。

| 軸 | 算出 | 値の分布 | null |
| --- | --- | --- | --- |
| Signal variety | Input tokenのうち`signal=<category>`の種類数（明示claimの行のみ。同義キー・deviceの違いはまとめる） | 1: 266、2: 200、3: 47、4: 9、5: 1（BALLOON TARGET）。0（自動のみ）は無し | 0 |
| Automation | 機能的actionのうちautomatic=trueの割合 | 0: 221、0.5: 152、1/3: 83、2/3: 27、1/4: 23、その他11 | 0 |
| Role transformation types | 役変化tokenの種類数（不存在確認なら0） | 0: 356、1: 79、2: 67、4: 11、3〜8: 10 | 0 |

- 523件すべてで、既定の2軸（Signal variety × Automation）の値がそろった（`axes_available`）。
- 案の固定例（「Axesの値が未知ならnull」「自動行動ゼロの確認ならAutomationは0」）を検査に加えた。

#### 点の重なり

値が少数の段階に集中するため、既定の2軸では523点が**26か所**にしか分かれない。

| 軸の組 | 異なる位置の数 | 最も多く重なる位置 |
| --- | --- | --- |
| Signal variety × Automation（既定） | 26 | (1, 0.5) に127点、(2, 0) に95点、(1, 0) に93点 |
| Signal variety × Role transformation types | 25 | (1, 0) に189点 |
| Automation × Role transformation types | 37 | (0, 0) に145点 |

解釈：どの組でも、少数の格子点に大量の点が積み重なる。案の「同点候補選択」「座標を保存したままの一時展開」は、補助ではなく、Axesの主な操作になる（問2）。

#### 記録側の確認事項（Automationに影響）

入力mappingから呼ばれるのに`automatic=true`と記録されたactionが、9件（9 variant）ある。

- THUNDERのturn、HAVE IT COMINGのfire、CATE Pのturn、PIZZA ARROWのrelease、M JAMMINGのjam、STAR EATERのdrift、Wokのtilt-pan、SEA VS ISLANDのdig、TOSSED HUMANS SPLIT OVERのplace-wall。
- THUNDERは、tapと壁際の自動反転を1つのturnにまとめた結果、Automationが1.0になっている。データ仕様の分割基準（「automaticと直接入力で発動方式が異なる場合は別actionにする」）からは、分けるべき候補。
- ただし、入力で位置を決めて自動で動くなど、正しく記録されている場合もあり得る（未確定）（問3）。

### 試行1から持ち越した判断材料：後始末の断片

試行1で、「後始末の断片（`trigger_op`と、actorがnullの世界側の処理）は試行2の後に判断する」と決めた。現行（tokens-0.2）と、これらを外した場合を比べた。

| Interactionsの扱い | 上位3近傍の現行との一致 | Interactionsのd=1（全ペア） | HOARD SPOUT↔PHASERUN | LEVITATION↔FRACAVE | LONG EDGE WINS↔MAGNETIC ACTION |
| --- | --- | --- | --- | --- | --- |
| 現行 | — | 0.10 | 0.538 | 0.443 | 0.376 |
| actor=noneの断片を外す | 0.932 | 0.11 | 0.557 | 0.427 | 0.400 |
| trigger_opを外す | 0.919 | 0.41 | 0.540 | 0.468 | 0.376 |
| 両方外す | 0.850 | 0.54 | 0.630 | 0.474 | 0.419 |

解釈：

- 片方だけ外しても、見かけの近さの例（HOARD SPOUT↔PHASERUN）はほとんど離れない。
- 両方外すと離れるが、Interactionsのd=1が54%に戻り、試行1で解いた「一律の罰点」の問題が半分戻る。
- HOARD SPOUTの近さには、記録が自機との接触までactorをnullにしているという、記録側の書き方も関わっている。
- 断片の種類で一律に外すより、現行のまま記録側の書き方を見直す方が筋がよいと考える（問5）。

### 試行2：著者に判断を仰ぐ事項

1. **射影パラメータ**：案の試行値（n_neighbors=15、min_dist=0.1、seed 42）のままでよいか。局所の一致を優先するなら、n_neighbors=5またはmin_dist=0.0が上回る（k=3で0.414 / 0.328、現行0.287）。どれでも、2Dの隣り合いはseedで半分入れ替わる。→ **著者判断（2026-10-23）：n_neighbors=5、min_dist=0.1（案B）。**
2. **Axesの重なり**：既定の2軸では523点が26か所に重なる（最大127点）。ビューア実装で、次のどれを採るか。→ **著者判断（2026-10-23）：(a)と(b)の併用。** 表示時だけ同じ位置の点を並べて全点を見せ、点を選ぶと同じ位置の候補一覧を出す。
   - (a) 案どおり同点候補の一覧と一時展開で扱う
   - (b) 表示時だけ、同じ格子点の点を小さく広げて見せる（座標は保存しない）
   - (c) 既定の軸の組を変える（ただし、どの組でも重なりは大きい）
3. **automatic=trueかつ入力から呼ばれるaction 9件**：KB保守として原資料で確認し、必要なら入力発動と自動発動のactionに分けるか、このままにするか。→ **著者指示（2026-10-23）：確認。** 原資料で確認した結果は「9件の確認結果」の節。→ **著者判断（2026-10-23）：直す。** 分割基準に合わない4件を分割した（「判断の反映」）。
4. **platformの代理になるtoken**：メニューのpause（`time_manipulation=pause|menu`）は、ほぼWindows作品だけが持つ。近傍への影響は小さい（Windows作品の上位3近傍の95%は不変）。tokenに残すか、案の「メニュー操作は対象外」に合わせてusage=menuを距離から外すか。→ **著者判断（2026-10-23）：外す**（tokens-0.3）。
5. **後始末の断片**（試行1からの持ち越し）：現行（tokens-0.2）のまま進め、HOARD SPOUTのような記録の書き方（自機との接触をactor=nullとする）は、別途KB保守の候補とする、でよいか。→ **著者判断（2026-10-23）：現行のまま進め、記録の見直しは候補とする。** [BACKLOG](../../../BACKLOG.md)の「Verification and coverage」に登録した。

#### 9件の確認結果（2026-10-23）

原資料の発動条件で、2種類に分かれた。

| 分類 | 作品・action | 原資料の発動条件 | 読み |
| --- | --- | --- | --- |
| 分割基準に合わない（4件） | THUNDER `turn` | `input.isJustPressed \|\| 端へ進む条件` で`vx*=-1` | 入力でも自動でも同じ処理が発動する。データ仕様の「automaticと直接入力で発動方式が異なる場合は別action」に従えば、入力のturn（automatic=false）と端での自動反転（automatic=true）に分ける候補 |
| | CATE P `turn` | `(ticks && input.isJustPressed) \|\| !player.pos.isInRect(9,9,82,82)` | 同上 |
| | PIZZA ARROW `release` | `input.isJustReleased \|\| arrow.x > 90` | 同上（離すか、端まで引いたら自動で放つ） |
| | M JAMMING `jam` | `input.isJustReleased \|\| robot.radius > 50` | 同上（離すか、半径が上限に達したら自動で発動） |
| 定義どおり（5件） | HAVE IT COMING `fire` | ポインタのy<.7の間、時計で自動的に撃つ。間隔と弾速はyで変わる | 入力は発動ではなく条件・量を決める |
| | STAR EATER `drift` | 常に自動で進み、holdの間は速さ1.8倍 | 入力は速さを変えるだけ |
| | Wok `tilt-pan` | 鍋の横の速度から自動で傾く（`pan.deg -= pan.vel.x*0.005`） | 入力は移動で、傾きはその結果 |
| | SEA VS ISLAND `dig` | ゲーム中は毎frame、mouseのあるcellを掘る（buttonは不要） | 入力は場所を決めるだけ |
| | TOSSED HUMANS SPLIT OVER `place-wall` | 11 frameごとに、そのときのmouse位置へ壁を置く | 入力は場所を決めるだけ |

分割基準に合わない4件を分けると、Automationは次のように変わる（試算、記録は未変更）。THUNDERは1.0→2/3、CATE Pは2/3→2/4、PIZZA ARROWは2/3→2/4、M JAMMINGは2/3→2/4。直すかどうかは著者判断（記録の補修はKB保守として、原資料の第二読とチェック記録の更新を伴う）。

これらの判断を受けてから、ビューア実装（Mechanics/Axesビューの追加）へ進む。

### 試行2：判断の反映（2026-10-23）

#### 記録の補修（KB保守）
THUNDER・CATE P・PIZZA ARROW・M JAMMINGの正規調査JSONで、入力でも自動でも発動していたactionを分割した。

- 入力で発動する側は元のIDのまま`automatic=false`とし、条件を入力の部分に限った（mappingの参照はそのまま）。
- 自動で発動する側は新しいaction（`turn-at-edge`、`turn-at-wall`、`release-at-limit`、`jam-at-limit`、`automatic=true`）として加え、同じ効果を持たせた。
- 元のclaim（THUNDERの`c15`は「方向差で別actionに分割しない」という当時の判断を含んでいた）を入力側の事実に書き直し、自動側の根拠として新しいclaim `c-split-20261023`（明示、原資料の該当行）を加えた。
- 項目別チェックの`record_sha256`・functional_actionsのrecord_ids/claim_ids・確認理由を更新し、各作品のREADMEに補修の注記を入れた。メカニクス検査（524記録）は合格した。
- Automationは、THUNDERが1.0→2/3、CATE P・PIZZA ARROW・M JAMMINGが2/3→1/2になった。

#### token定義（feature `tokens-0.3`）
usage=menuの時間操作（メニューの一時停止）からtokenを作らない。該当は28 variant（うちWindows作品22）。ルール上の一時停止（`pause|mechanic`）は残る。Windows作品の上位3近傍が同じplatformである割合は0.64→0.62になった。

#### 射影（projection `umap-precomputed-0.2`）
n_neighbors=5、min_dist=0.1、random_state=42。523件すべてを射影し、警告は従来と同じ2つだけだった。

| seed | k=3 | k=10 | k=15 | trustworthiness（k=15） | seed 42との2D近傍の一致（k=10） |
| --- | --- | --- | --- | --- | --- |
| 42（採用） | 0.416 | 0.374 | 0.348 | 0.840 | 1.000 |
| 0 | 0.428 | 0.369 | 0.347 | 0.835 | 0.618 |
| 1 | 0.439 | 0.368 | 0.350 | 0.844 | 0.660 |
| 2 | 0.438 | 0.370 | 0.348 | 0.839 | 0.585 |
| 3 | 0.423 | 0.372 | 0.350 | 0.845 | 0.694 |

細い腕や本体から離れた小さな鎖ができ、2Dでほぼ重なる点は約3割に増える（判断前の比較）。案のとおり、これらの形を「ジャンル」や「未探索の領域」と読まない説明と、重なった点の一時展開がビューアで要る。

#### Axesの表示（ビューア実装へ引き継ぐ）
既定の2軸は、補修後も26か所（最大128点）。同じ位置の点は、表示時だけ小さな円・格子に並べて全点を見せる。並べ方は表示専用で保存せず、値の差ではないことを凡例で示す。点を選ぶと、同じ位置の候補一覧を出す。

以上で試行2の確認事項はすべて決まった。次はビューア実装（[拡張案](#aba-games-atlas-ビューア拡張案)の「既存星図との統合案」「UI状態と遷移」以降）。

### 試行2：ファイル

- 射影・Axes：[scripts/build-atlas-layout.py](../../scripts/build-atlas-layout.py)（projection `umap-precomputed-0.1`）。Axesの定義と算出は[scripts/build-atlas.py](../../scripts/build-atlas.py)の`AXES`・`axes_for`。
- 検査：[tests/atlas-build.py](../../tests/atlas-build.py)。Axesの固定例（未知はnull、自動ゼロは0、不存在の確認は0、入力未確認はnull）、layoutsの構造（全variant、座標は有限、nullには理由、manifestのhash、mappedの一致）を追加した。
- 生成物：`data/atlas/layouts.json`（新規）。manifest.jsonの`projection`・`axes`・`counts.projected`、variants.jsonの`mapped`・`axes_available`を更新した。


## Atlas 試行3の報告：群・群の名前・規則の量×孤立度

2026-10-23。[拡張案](#aba-games-atlas-ビューア拡張案)の「次の作業」試行3の報告。試行2までの生成物（feature `stage1-core-sets-v1/tokens-0.3`、projection `umap-precomputed-0.2`、523 variant）は変えていない。元の距離から群（クラスタ）を作り、群ごとに偏っているtokenで群の名前を付け、Axesの候補として規則の量と孤立度を計算した。報告の時点ではビューアのUIを変えていない。確認事項は2026-10-23にすべて案のとおり著者判断を受けた（末尾「判断の反映」）。本文の数値は判断前（clusters-0.1）の値で、群の分け方・確かさ・軸の値は判断後も変わらない。

この報告はKBから派生したビューアの作業記録であり、個別ゲームのメカニクスを確定する資料ではない。「事実」は生成物から数えた値、「解釈」はエージェントの読み、「未確定」はまだ決まっていない点を示す。

### 試行3：生成物と再現

```sh
python3 work-star-map/scripts/build-atlas.py           # 特徴・距離・近傍。古いlayouts/clustersは消す
UV_CACHE_DIR=<書き込める場所> uv run ... python work-star-map/scripts/build-atlas-layout.py  # 射影とAxes（試行2と同じ）
python3 work-star-map/scripts/build-atlas-clusters.py  # 群と試行中の軸（標準ライブラリ）
python3 work-star-map/tests/atlas-build.py
```

- `build-atlas-clusters.py`は標準ライブラリだけで動く。群は`distances.json`の行列から作り、2D座標は「2Dとの整合」を測るためだけに読む。
- 平均連結の結合の高さが、scipy 1.14.1の`linkage(method='average')`と全522件一致することを確認した。
- 3つの生成器を順に2回実行し、全生成物のSHA-256が一致することを確認した（決定的）。
- 上流の生成器を再実行すると、古い`clusters.json`は自動で消える。古い群が新しい距離・座標と組になることはない。
- 新しい軸は`layouts.json`に値を入れたが、manifestでは`trial_axes.selectable=false`とした。ビューアの`mechanics.js`は初期3軸だけを選択肢に出すので、表示は変わらない。`tests/mechanics.cjs`は再生成後も合格した。
- 生成物・変更はまだコミットしていない。

### 群（事実）

群の作り方：平均連結の階層クラスタリングを、ある高さ（距離）で切る。異なるgameが3本未満の群は数えず、そのメンバーは「群に属さない」とする。同じgameのvariantだけでできた群も、この規則で除かれる。

切る高さは、分布を見て3段にした。

- 0.40以下：群は15以下で、属するのは50 variant以下。
- 0.70：172 variantの群が1つでき、全体の1/3をのみ込む。

そこで、その間の0.50・0.60・0.65を使った。

| 段 | 群の数 | 確かな群 | 属するvariant | 群に属さない | 最大の群（variant） | 大きさの中央値 |
| --- | --- | --- | --- | --- | --- | --- |
| h0.50 | 35 | 27 | 165 | 358 | 11 | 4 |
| h0.60 | 42 | 13 | 318 | 205 | 35 | 4 |
| h0.65 | 37 | 15 | 394 | 129 | 81 | 5 |

- 段は入れ子になっている。細かい段の群は、必ず粗い段の1つの群に含まれる。`clusters.json`の各群に`parent`・`children`として保存した。
- 群の大きさは、variant数とgame数の両方を保存した。この2つが違う群は4つだけだった。
  - h0.60-10：9 variant / 4 game（A7Xpg、Labyracer、Noiz2sa、PARSEC47）
  - h0.65-07：16 variant / 6 game（上の4作品とGunroar、Titanion）
  - h0.65-17：6 variant / 3 game（rRootage、Comraid、CircleCycle）
  - h0.65-23：4 variant / 3 game（HAKOSAN、MAZTIC、soniper）

#### 確かさ

各群について、次の18通りの条件で作り直した群のうち最もよく一致する群とのメンバーの重なり（Jaccard）を測った。

- 切る高さを±0.025動かす（2通り）
- 8カテゴリの重みをそれぞれ±20%変える（16通り）

18通りすべてで重なりが0.5以上なら「確か」とした。

- 細かい段（h0.50）では35群中27群が確かだった。
- 粗い段ほど不安定で、h0.60は42群中13群、h0.65は37群中15群。
- 最も崩しやすい条件：
  - h0.60では「Scoringの重み」が9群を崩した。
  - h0.65では「切る高さ」が6群を崩した。
- 最大の群h0.65-01（81 variant）は不安定（最小重なり0.36）。名前も「衝突で得点・時間順の得点」といった、広く当てはまるtokenになった（後述）。

#### 2Dとの整合

群に属するvariantについて、近い5点のうち同じ群の点の割合を、2D（UMAP）と元の距離の両方で測った。偶然に同じ群が入る割合（群の大きさから計算）とも比べた。

| 段 | 2Dの近い5点 | 元の距離の近い5点 | 偶然 |
| --- | --- | --- | --- |
| h0.50 | 0.417 | 0.558 | 0.009 |
| h0.60 | 0.461 | 0.591 | 0.024 |
| h0.65 | 0.530 | 0.642 | 0.055 |

- 事実：2Dでも、近い5点の4〜5割が同じ群だった。元の距離の値の75〜83%に当たり、偶然の値よりはるかに高い。
- 解釈：群は2D上でもおおむね固まって見えるので、Mechanicsに薄い領域として描く案は成り立つ。ただし半分前後の点は近くに別の群の点がある。領域の輪郭は重なりを許す形がよい。

#### 境界の作品

- 境界の作品は「自分の群のメンバーより、別の群のメンバーに平均で近い作品」と定義した（silhouetteが負）。
- 該当数：h0.50は165件中2件、h0.60は318件中29件、h0.65は394件中71件。
- 試行中の変更：当初は「群外の最も近い1作品が、群内の平均距離より近い作品」としていた。この定義だと、例えばh0.60-03では20作品全員が境界になったので変えた。

### 群の名前（事実と照合）

名前の規則：

- 群のgameの60%以上が持ち、群内の割合と群外の割合の差が大きいtokenを、最大3件選ぶ。
- 割合はgame単位で数える。variantの多い作品（Gunroarの4 variantなど）も1作品として数える。
- 1カテゴリから1件まで。当初は上位3件がすべて同じ入力（例：`signal=hold`、`signal>action=hold>move`、`action=move|continuous=true|automatic=false`）の言い換えになったため、試行中にこの制限を加えた。
- 制限を加えても、Input（`signal>action=…`）とActions（`action=…`）は同じ事実を別カテゴリで述べるので、両方が名前に入る群が多い。h0.50では35群中20群、h0.60では19群、h0.65では17群。

群のカード用に、次の値も保存した。

- 全員が持つtoken
- 割れているtoken（群内のgameの30〜70%が持つもの）
- 代表作（群内の平均距離が最小の作品）
- 境界の作品

#### 原資料での照合（4群と最大の群）

名前のtokenの元になった記録の行を開き、名前がメンバーの規則を正しく言い表しているかを見た。

**h0.60-03（20作品、確か）。名前：長押しで動く／連続・入力による移動／プレイヤーが得点を変える**

- TAPE J、KITE、SUB JUMP、STOMPSHELTER、LAVA SURFING、ROTATING TUNNELの記録を見た。いずれも「長押し（hold）の間、連続して自機を動かす」mappingとactionで、名前は正しい。
- 名前に出ない違い：
  - 動かす対象が位置か速度か（KITEは速度、ROTATING TUNNELは半径）
  - 離したときに何が起きるか
- 解釈：tokenは条件・数量を落としているので、「操作の骨格が同じ」以上の意味はない。案の「骨格が共通」という表記が必要な例。

**h0.60-06（15作品、確か、最小重なり0.82）。名前：時間切れ（timeout）で得点／世界が位置を動かす／長押し**

- BAROLL、TWIN JUMPERS、FLOATER、TILTED、GRAVITY DRIFT、EXPAND BOXESの得点イベントを見た。trigger.categoryは`timeout`だが、中身は「毎frameのスクロール量・距離・生存時間で加点」だった（`毎frame 1`、`scrollSpeed`、`multiplier`）。
- 事実：語彙の`timeout`は、この群では「時間の経過による定期的な加点」の意味で使われている。いまの`tokenText`は「Score on timeout」と表示し、時間切れで加点するように読めてしまう。
- 未確定：記録の値は変えていない。表示の書き方（例：「時間・距離で加点（timeout）」）か、語彙の定義を明確にするかは、著者の判断が要る。
- 2番目の名前（世界が位置を動かす）は群の93%が持つが、意味が広い。EXPAND BOXESは持たない。

**h0.65-07（6作品・16 variant、確か、最小重なり0.89）。名前：残り（life）が尽きて終わる／危険物が残りを減らす／標的の役割が外れる**

- A7Xpg、Labyracer、Gunroar（4 variant）の終了条件と被弾の記録を見た。いずれも「被弾で`left`／lifeが減り、0未満で終わる」で、名前は正しい。
- メンバーはA7Xpg、Gunroar、Labyracer、Noiz2sa、PARSEC47、Titanion。
- 解釈：残機制という、ブラウザのone-button作品にはまれな構造で、Windows向けフリーウェアの一群がまとまった。著者の制作環境・時期の違いが規則にも表れている可能性がある（制作の意図は確かめていない）。

**h0.60-30（4作品、確か、最小重なり1.0）。名前：世界が危険物を動かす／カメラmixed／収集物が得点に変わる**

- POLAR NS、LURE AWAY、DRUNK TILT、SCAFFOLD NOW（すべてFlash）の記録を見た。いずれも「時間とともに危険物・壁を一方向へ動かす」interactionと、`camera: mixed`を持つ。
- 名前は記録と一致する。ただし`camera=mixed`は、画面だけでは意味が伝わりにくい。

**h0.65-01（81作品、不安定）。名前：衝突で得点／時間順の得点（timing=sequence）／衝突で得点する作用**

- 事実：割れているtokenが多い。h0.60では7つの群（h0.60-02・05・07・11・12・19・29）とどの群にも属さない作品に分かれる。
- 解釈：「衝突で点が入る」という多くの作品に共通する性質でまとまった、受け皿の群。名前を出すと、ジャンルのように見えてしまう。

### 規則の量×孤立度（事実）

- **規則の量**：確認済みの異なるtokenの数。最小20、中央値52、最大202。
- **孤立度**：同じgameを除き、最も近い3作品（Nearestと同じ選び方）への元の距離の平均。最小0.218、第1四分位0.428、中央値0.501、第3四分位0.567、最大0.747。523件すべてで計算でき、nullは0件。

#### 相関（Spearman、523 variant）

| 組 | ρ |
| --- | --- |
| 規則の量 ～ 孤立度 | **0.079** |
| 記録の行数 ～ 孤立度 | −0.002 |
| 特徴のあるカテゴリ数 ～ 孤立度 | 0.248 |
| 著者の言明だけの記録 ～ 孤立度 | 0.056（中央値 0.540 / その他 0.500） |
| 規則の量 ～ 規則の量の影響を除いた孤立度 | −0.044 |
| 年 ～ 孤立度（参考、512件） | −0.268 |

- 規則の量と孤立度は、目安の|ρ|<0.3を満たした。当初案の「平均希少度」の0.64とは違い、2つの軸はほぼ独立している。
- 規則の量の影響を除いた値はほとんど変わらない。そのため、代替案の(a)（規則の量を点の大きさにする）と(b)（影響を除いた値を使う）は不要と判断した。
- 記録の薄さ（行数、著者の言明だけの記録）による偏りも小さい。
- 特徴のあるカテゴリ数との相関は0.25とやや高い。例えば、変身や資源変換を持つ作品は、持たない多数派から離れやすい。
- 参考に測った年との相関は−0.27だった。制作環境別の孤立度の中央値は次のとおり。

| 制作環境 | 件数 | 孤立度の中央値 |
| --- | --- | --- |
| browser | 327 | 0.469 |
| flash | 113 | 0.552 |
| windows | 28 | 0.571 |

- 解釈：調査済みの作品にはブラウザの小品が多く、互いに似ている。そのため、新しいブラウザ作品ほど孤立度が低く出る。孤立度は「調査済み作品の密度に対する相対値」で、規則そのものの珍しさだけを測るものではない。軸の説明で示す必要がある。

#### 両端の作品

- **最も孤立**：
  - Masashikun Hi!（0.747）
  - The Kibasen（PC-98、0.745）
  - Catalyst Reaction（0.740）
  - Fangs Out（Java3D、0.737）
  - Least Best Room（0.726）
  - Mazer Mayhem（XNA、0.724）
  - REV GRAV（0.712）
  - VISITAN（0.711）
  - L.A.2（0.708）
  - GearToyGear（0.707）
- **最も孤立していない**：
  - Noiz（Java・Palm、0.218）
  - FLOATER（0.237）
  - JUJUMP（0.251）
  - TILTED（0.269）
  - LIGHT DARK（0.274）
  - WallAll（0.288）
  - Noiz（WonderSwan、0.290）
  - Noizの3版は、registryで別のgame_idとした移植版（試行1の判断）。互いに一番近い相手になる。
- **規則が少なく孤立した作品**（規則の量35以下、孤立度0.6以上）：
  - Masashikun Hi!（31）
  - Palm Adventure（20）
  - SOROBAN FREAKS（27）
  - SLICK SLACK（34）
  - Cartographer's Expedition（35）
  - MAZTIC（35）
  - PingPongDash（32）
  - COT OFF LINE AMEBA（32）
  - CALC +-*/（34）

### 試行3：著者に判断を仰ぐ事項

1. **切る高さと最小の大きさ**：0.50 / 0.60 / 0.65の3段、異なるgame 3本以上でよいか。
   - 縮尺に応じて出し分けるなら、遠景をh0.65、拡大時をh0.50にする案。
   - 案：この3段のまま。
2. **不安定な群の扱い**：h0.60では42群中13群しか確かでない。
   - (a) 確かな群だけに名前を出し、不安定な群は名前なしの薄い領域にする
   - (b) 全群に名前を出し、確かさを濃淡で示す
   - (c) 確かさの基準をゆるめる（例：平均の重なりで判定）
   - 案：(a)。最大の群h0.65-01のような受け皿の群に名前が付かないため。
3. **名前の書き方**：
   - (i) InputとActionsの重複：名前を選ぶとき、2つを1つの観点として扱うか。そうすると、名前の残り2件に別の観点（得点・終了・変身など）が入る。案：1つの観点として扱う。
   - (ii) 得点の`timeout`：表示だけを「時間・距離で加点（timeout）」に変えるか、語彙の定義の確認を[データ方針](../../games/mechanics-data-plan.md)側のKB保守として別に扱うか。記録は変えていない。案：表示の書き換えを行い、語彙の確認をBACKLOGの候補にする。
4. **規則の量×孤立度の採用**：相関は目安を満たした。ビューア第2版で、Axesの選択肢に出すか。
   - 出す場合は、軸の説明に次を明記する。
     - 孤立度は調査済み作品の中での相対値で、ブラウザ作品の多さの影響を受ける（年との相関−0.27）。
     - Noveltyではない。
   - 案：出す。既定の軸は今のまま（Signal variety × Automation）。
5. **境界の作品の定義**：試行中に、平均距離の比較（silhouette）に変えた。この定義でよいか。

### 試行3：判断の反映（2026-10-23）

著者は5項目すべてを案のとおりとした。

1. **切る高さと最小の大きさ**：0.50 / 0.60 / 0.65、異なるgame 3本以上のまま。ビューアでは、遠景で粗い段、拡大につれて中間・細かい段を出す。
2. **不安定な群**：名前を付けず、灰色の薄い領域で示す。群のカードは開け、不安定であることと最も崩れた条件を示す。
3. **名前の書き方**：
   - (i) 生成器でInputとActionsを1つの観点として扱うようにした（clusters `clusters-0.2`）。名前の残りに得点・終了・作用などが入る。例：h0.60-03は「長押しで動く／プレイヤーが得点を変える／衝突で終わる」。群の分け方・確かさは変わらない。
   - 残る重複：得点の`score_trigger`と作用の`trigger_op=…|score`も、同じ事実を別カテゴリで述べる。例えばh0.65-01・h0.65-05では、名前の3件中2件がこの組になる。今回の判断の範囲外なので変えていない。
   - (ii) ビューアの表示を変えた。得点の`timeout`は「Scores over time or distance (timeout)」、作用の`timeout`は「A timer (timeout) causes …」（同日、tokenの表示全体を短い英文に改めた。DESIGN.md「表記」）。語彙の確認は、[BACKLOG](../../../BACKLOG.md)の「Verification and coverage」に候補として加えた。記録は変えていない。
4. **規則の量×孤立度**：`layouts.json`の`axes`にRule count・Isolationを加え、ビューアの選択肢に出した。既定は今のまま。
   - 採用は相関の目安に連動する。生成時に|ρ|が0.3以上になった場合は、生成器が自動で選択肢から外す（manifest `trial_axes.selectable`）。
   - 軸を使っている間は、Axesの注記と詳細に、規則の量と孤立度の注意書きを示す。
5. **境界の作品**：平均距離の比較（silhouetteが負）のまま。

6. **ありふれた要素を名前から外す**（同日の追加判断）：全体のgameの30%以上が持つtokenは、名前の候補にしない（clusters `clusters-0.3`、`share_all`を各tokenに保存）。群のメンバー・領域・色・確かさは変わらない。
   - 名前が短くなった群：h0.65-02（44作品）は「Point to move」の1件だけになった。
   - 名前の要素が減ったり入れ替わったりした例：h0.60-03は「Hold to move / The player scores / The run ends on collision (failure)」から「Hold to move / Collision has no direct effect」に変わった。
   - 未確定：「Collision has no direct effect」（`trigger_op=collision|-`、触れても直接の作用がない接触）や「The game moves things」のように、偏りはあるが意味の伝わりにくい要素が名前に出るようになった。
   - 未確定：得点のきっかけ（例：「Reaching a threshold causes scoring / Scores at a threshold」）の重複は残る（h0.50-08、h0.60-28、h0.65-18・25・33）。

7. **不安定な群を表示しない**（同日の追加判断）：2.の「名前なしの灰色の領域」をやめ、不安定な群は表示も選択もしない。`clusters.json`には残す。
8. **jsgame256のやり直し処理を比較から外す**（同日の追加判断）：著者の言明「やり直しはゲームの特徴ではなく、256文字以内で実装するための制約でやむなくなっている」（2026-10-23）を受け、inoutcar、lineart、snowdrop、boxpress、piyopoyonの衝突時に得点とフレームカウンター`T`を戻す効果9件を、Atlasのtokenから除外した（feature `tokens-0.4`、生成器0.4.0の`CONSTRAINT_EXCLUSIONS`。記録のJSONは変えず、除外したtoken 18件はmanifestの`constraint_exclusions`に残す）。「衝突でrunが失敗として終わる」終了条件は残した。
   - 影響：似ている作品3本が変わったのは13 variant（jsgame256の作品と、それを近傍に持つSIDE TO SIDE・PILEUP・Suzuriなど）。群「Scores at a threshold / Point to move / The player changes a timer」（boxpress・lineart・piyopoyon・snowdropなど）は不安定になり、表示されなくなった。
   - 作り直し後の値：群は細かい段34（確か27）、中間42（13）、粗い段38（15）。規則の量と孤立度の相関はρ=0.070。2Dとの整合（近い5点のうち同じ群）は0.43 / 0.47 / 0.53。本文の数値はtokens-0.3のまま。
   - 未確定：boxpressとpiyopoyonの記録には終了条件がなく、衝突の結果がやり直しの効果としてしか書かれていない。除外後、この2作品では衝突の結果がtokenに現れない。衝突を失敗として記録し直すかは、KB保守として別に判断する。
9. **アイテムの取得の表記と名前**（同日の追加判断）：記録の語彙に取得の作用がないため、取得は「プレイヤーがcollectibleを除去する（destroy）」と記録されている。`interaction=player|destroy|collectible`は523 variant中110が持ち、きっかけは衝突76・回収31・接近11などで、ほぼすべてがアイテムの取得だった。そのうち95作品は「A collectible turns into …」の資源変換も持ち、同じ出来事を2つの面から記録している。
   - 表示を「The player picks up a collectible」に改めた。
   - 名前を選ぶとき、2つを1つの観点として扱う（clusters `clusters-0.4`）。h0.50-21は「A collectible turns into score (used up) / Point to move / Speed increases over play」になった。群の分け方は変わらない。
   - 距離では、今も同じ出来事を2つのtokenとして数えている（tokenの定義は変えていない）。
   - 未確定：得点のきっかけ（「Scores by collecting」）と資源変換（「turns into score」）が並ぶ重複は残る（例：h0.50-20）。
10. **token点検**（同日）：不適切な要素・自明な要素を全体で点検した。判断と反映（`timing=sequence`の除外、feature `tokens-0.5`など）は[token点検](atlas-token-audits.md#atlas-token点検不適切な要素と自明な要素)に記録した。

ビューア第2版も同日に実装した。詳細は[DESIGN.md](../../DESIGN.md#mechanics--axes-第2版群と似ている理由--2026-10-23)。

- 検査：`tests/mechanics.cjs`に次を加えた。既存7検査と`tests/atlas-build.py`も合格した。
  - 群の段の切り替えと、確かな群だけに名前が付くこと
  - 群のカードと直接リンク
  - 寄与バー
  - 光らせた件数が`features.json`から数えた件数と一致すること
  - Group色
  - 新しい軸の目盛りと注記
  - `timeout`の表記
- 性能（Chromiumヘッドレス、1440×1000）：
  - 連続パンのフレーム間隔p95は約17ms（Star・Mechanics・Axes）
  - 選択から詳細表示までのp95は約28〜39ms

### 試行3：ファイル

- 群と試行中の軸：[scripts/build-atlas-clusters.py](../../scripts/build-atlas-clusters.py)（clusters `clusters-0.1`、標準ライブラリ）
- 上流の生成器：[scripts/build-atlas.py](../../scripts/build-atlas.py)は古い`clusters.json`も消すようにした。[scripts/build-atlas-layout.py](../../scripts/build-atlas-layout.py)は、layoutsを書き直すとき`clusters.json`とmanifestの試行3の項目を消す。
- 検査：[tests/atlas-build.py](../../tests/atlas-build.py)に次の固定例を追加した。
  - 同じtokenの作品は同じ群になる。
  - 全員が持つtokenは名前にならない。
  - 同じgameだけの群は数えない。
  - 同じ特徴の作品の孤立度は0。
  - 比較相手が3本未満ならnull。
  - 段は入れ子になる。
- 検査：生成物の構造検査（1つの段で重複しないメンバー、群に属さない作品との合計、名前tokenの件数、親子の包含、試行中の軸の値、hash）も追加した。
- 生成物：
  - `data/atlas/clusters.json`（新規）
