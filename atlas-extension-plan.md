# ABA Games Atlas ビューア拡張案

2026-10-07の著者による2D Visualization Specificationとレビューをまとめた設計案。同日の初期調査後の指示に基づき、全ゲームの第1段階調査と初期比較profileの必要項目を揃えた。第1段階は2026-10-22に完了した（対象508候補の必要15項目確認、実523 variantの第二読。[第1段階調査記録](games/mechanics-stage1.md#最終の到達状態)）。2026-10-22に、完了後の状態と著者判断（根拠の種類と確定していない値の扱い）をこの案へ反映した。2026-10-22〜23に試行1（特徴・距離・近傍）と試行2（射影・Axes）を終え、2026-10-23にMechanics / Axesビューの初版を実装した。同日、類似の理由と群の見せ方、規則の量×孤立度の軸を試す試行3を計画・実施し、著者の判断を受けてビューア第2版を実装した（[次の作業](#試行3群似ている理由規則の量孤立度2026-10-23計画)）。著者案の探索体験を維持し、未調査の扱い・射影の解釈・既存ビューとの統合はレビューからの修正提案として記録する。

調査方法と正規データは[ゲームメカニクスデータ拡充方針](games/mechanics-data-plan.md)を参照する。このファイルはKBから派生したビューアの設計文書であり、個別ゲームのメカニクスを確定する資料ではない。

## 次の作業（2026-10-22、別セッションはここから読む）

著者は2026-10-22にこの案を進めることを指示した。作業は試行1→試行2→ビューア実装→試行3→ビューア第2版の順で、各試行の終わりに報告して著者の判断を受けてから次へ進む。以下の各節（契約案を含む）は仕様であり、この節が作業の範囲と順序を決める。

### 試行1：特徴・距離・近傍（2026-10-22完了）

2026-10-22に生成器・検査・生成物を作り、[試行1の報告](atlas-trial-1.md)を書いた。同日の著者判断で、Interactionsのtokenを案(d)（単独の役、`actor役|operation|target`と`trigger|operation`の2断片、feature版tokens-0.2）へ変え、チェック記録のID取り違え2件を原資料で再確認して修正し、別game_idの移植版はregistryの区分のままとした。523/523 variantが配置候補。残りの確認事項も同日に著者判断済み（カテゴリをまたぐ要約・語彙版・分類値nullの行は現行のまま、生成物はリポジトリに入れる、後始末の断片は試行2の後に判断）。以下は試行1の指示（当初の範囲）。

- **範囲**：`stage1-core-sets-v1` profileで、実523 variantの特徴token、距離、近傍を生成する。射影（UMAP）、Axes、ビューアのUI変更は含めない。
- **入力**：正規調査JSON（`games/mechanics/*/*.json`、researchedのみ）、[項目別チェック](games/mechanics/stage1-checks.json)のslot判定と採用Pointer（`selection`）、[語彙](games/mechanics/vocabulary.json)、[registry](games/mechanics/registry.json)。チェック記録の`record_sha256`と記録の実hashが一致しないvariantは生成を止めて報告する。正規データは書き換えない。
- **生成器**：`work-star-map/scripts/build-atlas.py`。試行1は標準ライブラリだけで書く。
- **出力**：`work-star-map/data/atlas/` の manifest.json、variants.json、features.json、distances.json、neighbors.json（形式は「生成データの契約」）。layouts.jsonは試行2で作る。ビューアはまだこれらを読まない。
- **検査**：「検証用固定例と受入条件」の人工データ例を、`work-star-map/tests/` の検査として実装する。生成物の構造検査（行列の対称性・値域・対角0、近傍のgame重複除去、tokenの根拠Pointer）も含める。
- **成果物**：`work-star-map/atlas-trial-1.md` に試行の報告を書く。内容は次のとおり。
  - 生成数、配置候補・除外の数と理由、根拠規則で外したtokenの一覧（manifestと同じ）
  - 語彙版の混在と記録の粒度差の点検結果
  - 代表ペア（近い・遠い・行数の少ない記録どうし・著者の言明だけの記録を含む）の類似理由と相違を原資料へ戻って照合した結果
  - 重みを±20%変えたときの上位3近傍の重なり
- **著者に判断を仰いで止まる所**：重み・profile・token定義を案から変える前、語彙版の対策を選ぶ前、規則の文言だけで外すか決まらないtokenがあるとき。

### 試行2：射影とAxes（2026-10-23完了）

2026-10-22に射影・Axesの生成器と`layouts.json`を作り、[試行2の報告](atlas-trial-2.md)を書いた。2026-10-23の著者判断で、射影はn_neighbors=5とし（projection `umap-precomputed-0.2`）、メニューの一時停止をtokenから外し（feature `tokens-0.3`）、入力と自動の両方で発動していた4作品のactionを記録側で分割し、Axesの重なりは同点候補の一覧と表示時の並べ方を併用することにした。後始末の断片は現行のまま進め、HOARD SPOUTの記録の見直しをBACKLOGの候補とした。523/523 variantを射影済み。以下は試行2の指示（当初の範囲）。

試行1の結果を著者が確認してから行う。UMAP等の外部moduleは`uv`で導入してよい（著者、2026-10-22）。projectのPythonへ直接pip installせず、`uv run --with <package>==<version>` 等で版を固定して実行し、使った版をmanifestへ記録する。「射影条件と配置の更新」「初期Axesの定義」に従ってlayouts.jsonを作り、複数seedでの元空間近傍と2D近傍の一致率を報告する。

### ビューア実装（2026-10-23初版）

2026-10-23に、著者の指示でStar / Timelineを残したままMechanics / Axesを加えた。実装した範囲と判断は[DESIGN.md](DESIGN.md#mechanics--axes-ビュー--2026-10-23)、検証結果は[README](README.md#検証)。実機・利用者による探索評価は未実施。以下は当初の指示。

「既存星図との統合案」「UI状態と遷移」以降に従い、既存のStar/Timelineを壊さずにMechanics/Axesを加える。ブラウザ側は依存のない静的実装という既存方針（[README](README.md)）を保つ。

### 試行3：群・似ている理由・規則の量×孤立度（2026-10-23計画）

2026-10-23に生成器・検査・生成物を作り、[試行3の報告](atlas-trial-3.md)を書いた。同日、著者は確認事項5つをすべて案のとおりとした（群の名前ではInputとActionsを1つの観点にする、不安定な群は名前なし、得点の`timeout`は表示を変えて語彙の確認をBACKLOGへ、Rule count・Isolationを選択肢に出す、境界はsilhouette）。同日の追加判断で、ありふれた要素を群の名前から外し、不安定な群を表示しないことにし、jsgame256のやり直し処理を比較から外した（feature `tokens-0.4`）。続く[token点検](atlas-token-audit.md)の判断で、処理順の`timing=sequence`を外した（feature `tokens-0.5`）。これを反映し、ビューア第2版を実装した（[DESIGN.md](DESIGN.md#mechanics--axes-第2版群と似ている理由--2026-10-23)）。以下は試行3の指示。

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

## 目的と探索体験

似たルールの作品、見た目やジャンルを越えた構造的類似、時代・platformによる偏り、比較対象内で特徴的な作品を探索する。

体験の中心は「全体を見る → 選ぶ → 構造を理解する → 類似作品を見る → 2本の違いを比較する」。情報量の多さを常時表示の目的にしない。位置、類似作品、根拠付きの因果構造へ圧縮する。

## 既存星図との統合案

現在のStarとTimelineを維持し、次の操作へまとめる案とする。

```text
View:  Star / Timeline / Mechanics / Axes
Color: Image / Year / Platform / Input / None
Search
```

著者原案はSimilarity / Axesの2ビュー、初期表示Similarity、初期色Year。統合案ではMechanicsをSimilarityの表示名候補とし、当面の初期表示はStar・Imageを維持する。Mechanics選択時の初期色はYearを候補とし、ビュー別に色選択を記憶する。十分な調査範囲が揃った後に初期ビューの変更を検討する。

高度な分析・フィルタ・年代スライダー・Density表示は初期版に含めない。既存のパン・ズーム・Help・キーボード操作・一覧・公開先リンクへの導線は維持し、主操作の3要素と補助操作を区別する。

選択作品、検索、詳細を閉じた際の探索状態を引き継ぐ。ビュー切り替えは基準作品の画面内位置を保って遷移し、倍率はビュー別に記憶する。同じ倍率数値が異なる配置で同じ見え方を意味するとはみなさない。対象variantがない作品からMechanicsへ移る場合は、位置を捏造せず未配置と説明する。

## 点の単位と対象範囲

1点は調査対象のruleset/variant。大きなルール差がなければ統合し、差の判定はデータ仕様に従う。同一作品のvariantは選択時だけ細線で結ぶ。

全カタログにはツールも含まれる。メカニクス比較対象のゲーム、十分調査できたvariant、未調査、対象外を区別する。Similarityへ配置する最低条件は、[第1段階・Atlas共通チェック表](games/mechanics-data-plan.md#第1段階atlas共通チェック表)を満たす主要ルールprofileとする。全敵・全stageの網羅は要求しない。情報不足を特徴なしに変換して配置しない。

`Mechanics mapped: n / eligible variants` と作品単位の対応数を区別して表示する。未調査の作品はStar・Timeline・検索・一覧から参照できる。低confidenceを薄くするだけでは配置の信頼性を説明できないため、配置条件と詳細の調査状態を優先する。

## 特徴表現と距離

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

## Mechanics表示と射影

UMAP等の座標は探索用。軸名を付けず、近傍候補の発見に使う。「遠い＝異なる」「空白＝未探索」「2D面積＝coverage」「cluster＝客観的ジャンル」と解釈しない。射影上の密集を元空間の密度とみなさない。

表示用座標、距離、近傍を別々に保存する。データ版、特徴量版、重み、射影手法・パラメータ、seedを保存する。改訂時は以前の配置への整列を検討し、変化と実際のメカニクス差を混同しない。

重なりは選択候補一覧や一時展開で解決する。表示の微小なずらしは分析距離に反映しない。特徴量が同一なら距離ゼロを許容し、別作品であることを保持する。

群を表示する場合は、射影上の密集からではなく元の距離から作った群だけを使い、名前には群に偏るtokenとその出現率を示す（試行3、2026-10-23計画）。群はジャンルではない。

## Axes

意味のある軸を直接表示し、Axes選択時のみX/Y選択を出す。候補はInput complexity、Action directness、Automation、Risk agency、Object transformation、Resource coupling、Spatial persistence、Temporal commitment、Score/survival coupling、Hardware dependence。

各軸に定義、算出規則、段階または値域、参照根拠、不明値処理を設ける。初期は測定仕様が確定した2〜3軸のみ。未知の値をゼロへ置かず、軸値不足として説明する。任意schema fieldの組み合わせや、エージェントの印象による連続値評価は導入しない。

## 色・点・情報表示

位置と色を独立させ、小さな凡例を表示する。年の推定・範囲、複数platformはhover/詳細で補足し、年代台帳の確実性を失わない。Inputはfamily分類が定義できてから追加する。著者原案のGame familyとHardware dependenceも、語彙・値が確定してからの候補とする。

点は原則同サイズ。通常・選択・検索/関連の強調を区別する。色だけに依存せず選択輪郭等を併用する。画像は既存の拡大時表示を利用できるが、重なりと性能を確認する。

PC hoverはタイトル、variant、年/platform、特徴最大3件。モバイルは最初のtapで選択と簡易情報を表示し、そこから詳細を開く。hover必須にせずキーボードでも選択できる。

詳細には比較が「第1段階で確認した主要ルール」であることを示し、「この作品の因果構造」「類似を支える特徴」「不確実性」「根拠へのリンク」を表示する。JSON全体は通常画面へ出さない。未検証の説明を生成して埋めない。役割変化の図は、同一個体の変化と別個体生成を区別し、各作品の調査結果から作る。

## 類似作品・比較・検索

Nearestは元の高次元距離で別ゲームを最大3本。同じゲームのvariantは別枠とし、3枠を埋め尽くさない。比較可能量不足なら件数を減らし、理由を表示する。類似理由最大3件は距離への寄与と確認済み構造に基づく。数値を出す場合は定義を説明し、類似度を確率として扱わない。

Compareを押したときだけ2本を比較する。共通と相違、variant、根拠、不明を表示する。不明な項目を相違・不存在と扱わない。終了時は元の選択・視点へ戻す。

タイトル検索は選択・画面内への移動を行い、Mechanicsでは元空間の近傍を強調する。2D上の周囲を類似作品の根拠にしない。複数variantの作品ではvariant選択を可能にし、未配置作品でも既存の詳細へ到達できる。

デスクトップ詳細は右側、モバイルは下部を候補とする。詳細を開くことで点が隠れず、閉じた際に探索位置へ戻る現在の挙動を引き継ぐ。

## 将来の分析指標

Coverage、Diversity、Density、Noveltyは初期版に実装しない。元の特徴空間で計算しても、語彙・重み・調査範囲への依存は残る。

Coverageには母集団や参照設計空間の定義が必要。DiversityとDensityはゲーム数とvariant数を区別する。Noveltyは「調査済みの過去作品との距離」であり、世界的な新規性を意味しない。仮年代、同年内順序、調査漏れによる不確実性も保存する。試行3の孤立度は年代を考慮しない調査済み作品内の近傍距離であり、Noveltyの代わりとして扱わない。

## 実装前の試行と受入条件

1. 第1段階の共通チェック表とprofile判定を照合する。初期3作品・6 variantを含む実523 variantは全slot第二読を終え、[項目別チェック](games/mechanics/stage1-checks.json)で全件eligible（2026-10-22）。生成器はこのチェック記録のslot判定と採用Pointerを読み、JSON検査合格だけで配置可能としない。
2. 複数の比較ペアで距離の寄与を説明できるか確認する。特定の作品群だけの射影を全体の設計空間として解釈しない。
3. UIより先に、523 variant全体の特徴・距離・近傍をオフラインで一度生成し、代表ペアの類似理由を原資料へ戻って点検する。語彙版の混在と記録の粒度差の影響（後述の検証）を確かめてから、重み・seed・パラメータ変更時の近傍と射影の変化を確認する。全敵・全stage調査はこの試行の前提にしない。
4. 固定データ版で距離・近傍・座標をオフライン生成し、既存ビューアへ追加する。
5. Star/Timeline、検索、詳細の復帰、variant選択、色凡例、未調査表示、PC/モバイル/キーボード、モーション低減、点の重なりを検証する。

説明可能な類似理由と根拠接続を優先する。UMAPの見た目のまとまりだけを成功条件にしない。

## 実装用契約案（0.2-draft）

以下は実装を始めるための暫定仕様であり、検証済みの分類・距離・閾値ではない。調査レコードと変換器の試行を先行し、採用値が変わればfeature/projection版を更新する。生成器は試行1で、ランタイム実装は試行2の判断後に作る（冒頭の「次の作業」）。

### 第1段階調査との契約

初期profileは `stage1-core-sets-v1`。必要slotと調査範囲の正本は[第1段階・Atlas共通チェック表](games/mechanics-data-plan.md#第1段階atlas共通チェック表)。旧案の `core-sets-v1` は採用前の案として置き換える。これはfeature/profile仕様の変更であり、正規調査JSONのschema_version 0.1を変更した意味ではない。

距離とAxesは、この共通範囲の主要ルールだけを対象にする。全敵・全stage・全弾幕の調査を初期版の前提にしない。生成器はscopeの確認、slotごとの採用record ID/JSON Pointerとclaim、列挙または不存在の根拠をmanifestに固定する。正規JSONには範囲外の知識も保存できるが、配列全件を無条件にtoken化しない。同じprofileの作品間で範囲を狭めたり、調査量の多い作品だけ稀な例外を加算したりしない。

第1段階を全対象で実施したこと、必要slotの確認、距離比較可能、射影成功を別の状態として持つ。資料取得不能、不明、未分類の作品は未配置の理由を表示し、Star/Timeline・検索・詳細から参照できる。全対象を一巡しても全点の配置は保証しない。

### 特徴量の変換表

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

### 第1段階profileと採用条件

初期版は共通チェック表の必要slotを満たしたvariantの集合を作る。「profile成立」は主要ルールの共通範囲での確認であり、ゲーム全体の全ルールを確認した意味ではない。カテゴリに次の状態を付ける。

- `known_present`：profileの必要slotを確認し、tokenが存在する。
- `known_absent`：当該slot/カテゴリの不存在・適用不能を、第1段階の共通ルール範囲内で根拠付き確認している。全敵・全stageの不存在を主張しない。
- `incomplete`：必要slotが未調査、不明、未分類、または推定のみ。

各slotに必要なclaimは初期はexplicitに限る。inferredは説明欄で推定と明示して利用できるが、距離用の不足を埋めない。セクションcoverage=confirmedだけでは採用しない。field_coverage、claim対象、調査scopeと必要属性を照合する。詳細説明用の属性が不明でも、profileで採用しない属性なら配置条件に影響しない。特にscore_survival_relation、全敵の得点量、乱数分布、可逆性の未調査だけを理由に除外しない。重要なactionの既知の効果が自由文にしかない等の記録欠落は、profile判定前に補修する。

#### 根拠の種類と確定していない値（2026-10-22著者判断）

- 資料が残らず著者の言明だけを根拠にした記録（PingPongDash、SPRINGING TREE、BOUNCY BALLS、ROBOT SWARM。根拠はsource type `author_commentary`、observation_kind `reported`）は、他の記録と同じ条件で配置に含める（著者：「配置に含める」）。実装は未確認なので、詳細に根拠の種類を表示する。
- tokenは根拠単位でも判定する。tokenを生む行のevidence_idsが推定（inferred/uncertain）のclaimだけなら、そのtokenを距離へ入れない（2026-10-22時点ではrRootageのtiming 1件）。明示claimを1件以上含む行はtokenにし、推定の部分は詳細に表示する（METEORITE（PC-6001）のVRAM state、BOOMERANG DEFENSE）。
- `(unverified)`/`(inferred)` は記録の自由文（expression・notes・boundary_scope等）にだけ書かれている。自由文は初期tokenに入らないので、ラベル自体は距離へ影響しない。同じ行の分類欄（operation・target等）は、ラベルが数量・付随する値・変数名の不確かさを述べるだけならtokenにする。ラベルが効く対象そのもの（targetの参照先）を確定できないと述べる場合だけ、そのeffect由来のtokenを外す。2026-10-22時点で外れるのはYOU HAVE ONE SHOTのshot中の敵の速さ（`interaction:time-freeze`のeffect、逆コンパイル上の受け手が`_temp_`）1件。
- 生成器は記録のschemaを変えず、token化する行と同じ行の自由文からラベルを拾い、上の規則で外したtokenと使ったtokenを、JSON Pointer・理由とともにmanifestへ書き出す。外すかどうかの判定が規則の文言だけで決まらない行は、生成器が自動で決めず一覧に出して確認する。

配置候補はresearchedのゲームvariant、参照検査に合格、8カテゴリすべてknown_presentまたはknown_absent、Actionsに1件以上の確認済み行動があるもの。synthetic_example、ツール、対象版不明でclaimの適用範囲が定まらないものは除外する。excluded理由をコードと説明で保持する。

これにより候補ペアは同じprofileで比較できる。条件を緩める場合は別profileを定義し、異なるprofileの距離・順位を同列に混ぜない。部分調査データからのペアごとの欠損除外方式は将来候補であり、初期版では実装しない。

### 距離、順位、寄与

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

### 射影条件と配置の更新

初期UMAPはprecomputed距離、2成分、random_state=42、min_dist=0.1、n_neighbors=min(5,N−1)とする（2026-10-23著者判断。当初の試行値15より近い3作品の一致が高い。試行2の報告に比較を記録）。使用ライブラリ版、全パラメータ、候補ID順序をmanifestへ固定する。これらは見た目の正解を意味しない。

N<5または異なるgameが3本未満なら射影を実行せず、Mechanicsに `Not enough comparable variants` を表示してAxes・一覧へ誘導する。少数の試行は距離・説明の確認に使う。条件を満たしても独立した距離構造が乏しい場合は重なりを隠さず説明する。

行列は有限・対称・対角0を検査する。nullを1や平均へ置換して射影しない。射影結果に非有限座標や切断がある点は `projection_failed` とし、近傍比較可能でも未配置とする。投影済みと距離比較可能の状態を分離する。

孤立点を人工的な中央・端へ置いて類似性を捏造しない。表示の重なりは座標を保存したまま一時展開する。Axesの同点も同様に扱う。

改訂時は共有するvariantのうち特徴変更のない点を基準に、平行移動・回転・一様拡縮で旧配置へ整列する。基準点が3つ未満、非共線の基準がない場合は整列を省略して記録する。整列後の移動量を保存し、大きく動いたことをメカニクス変更と断定しない。

### 初期Axesの定義

2026-11-05、著者の判断でAxesビューを廃止した。指標は色（Automation・Isolation）、InputのDiscreteの分割（Signal variety）、Mechanicsの一覧の並べ替え（全指標）に移した。経緯は[DESIGN.md](DESIGN.md#axesビューの廃止--2026-11-05)。以下は当時の記録。

2026-10-23の軸の見直し（著者判断）で、Role transformation typesは、両側に役割がある変化だけを数えるRole swapsに置き換えた。Year（カタログ項目の最初の年）を加え、Rule countを外した。Isolationは残した。経緯は[DESIGN.md](DESIGN.md#軸の見直し--2026-10-23)。下の表は当初の定義。

初期候補を以下の3軸に絞る。元案の主観的なInput complexityを、そのまま数値化せずSignal varietyへ言い換える。デフォルトはSignal variety × Automation。軸値は射影可能かとは独立して算出する。

| 軸 | 定義・値 | 算出条件 |
| --- | --- | --- |
| Signal variety | 共通範囲のゲーム進行中mappingが参照するsignal.categoryの異なる種類数。非負整数。 | 範囲内の機能的mappingと参照signalを列挙済み。メニュー・同義キーは加算しない。別deviceの同じ信号種類は重複除去。自動のみの確認なら0。 |
| Automation | 共通範囲のautomatic=trueのaction数 / 共通範囲の機能的action数。0〜1。 | プレイヤー・操作対象の入力行動と自動機能を同じ分割基準で列挙し、automatic真偽を確認。敵AI・メニュー・演出は除外。範囲内actionゼロ、列挙不足、automatic不明ならnull。 |
| Role transformation types | 共通範囲の主要対象について、重複除去したremove_roles→add_rolesの組み合わせ数。非負整数。 | 範囲内role_transitionsを列挙済み。根拠付き不在確認なら0。列挙不足・個体の同一性不明ならnull。全敵の変身数ではない。 |

値ごとにscope・採用record IDと根拠参照を保存し、軸名の補足に「第1段階の主要ルール」を示す。軸の必要slotだけ満たせばMechanics未配置でもAxesへ表示できる。Automationは記録粒度に依存するためデータ仕様の分割基準を固定し、試行で感度を確認する。数値の大きさを優秀さ・複雑さと解釈しない。他の候補軸は定義待ちとして選択肢へ出さない。規則の量（rule_count）と孤立度（isolation）は試行3で試作し、相関の確認と著者の判断の後に選択肢へ出すかを決める。

初期3軸は値が少数の段階に集中し、既定の2軸では523点が26か所に積み重なる（最大128点）。このため、同じ位置の点は表示時だけ小さな円・格子に並べて全点を見せ（並べ方は表示専用で保存せず、値の差ではないことを凡例で示す）、点を選ぶと同じ位置の候補一覧を出す（2026-10-23著者判断）。Axesで値が揃わない点は描画せず、件数と理由を一覧で見せる。範囲は確認済みの値から決め、全点同値ならその値を中心に余白を取る。表示範囲が版間で変わったことを記録する。選択中の軸を同じものにする操作は許容し、同点候補選択を提供する。

### 生成データの契約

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

### UI状態と遷移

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

### 色と説明の生成規則

Yearは全カタログの採用年代範囲に基づく連続色を共通に使い、ビューの切り替えや検索で色域を変えない。固定した年域と色の停止点をmanifestに記録する。年範囲は開始年で色を付け、凡例・詳細でその規則と範囲を示す。推定・改訂fallbackはhover/詳細に注記。不明年は中立灰とし、推定年を不明扱いしない。

Platformは対象variantに実際に適用するplatformを使用する。複数なら専用 `Multiple`、不明なら `Unknown` の色。色の安定した対応表を表示版ごとに保存し、項目が多いときは凡例を開いて確認できるようにする。game全体の全移植先でvariantを塗らない。

Inputはsignalを分類し、`Discrete`（press/release/hold/discrete_direction）、`Continuous`（absolute_position/relative_motion/analog_value）、`Gesture`（path/gesture/tap_frequency）、複数familyは `Mixed`、入力なし確認は `Automatic only`、不明は `Unknown`。holdの連続動作とcontinuous信号を同一視しない。未分類語がある場合はUnknownと理由を示す。

Imageは既存のpaletteを利用し、画像の有彩色不足の白と未取得の灰を区別する。Noneは共通の中立色。各色モードには現在の意味を示す凡例を設け、confidenceを色へ兼用しない。

類似理由は共有tokenとカテゴリ寄与から定型文で生成する。正の共有tokenがあるカテゴリのみ候補にし、重み付き共有度、固定カテゴリ順、token順で最大3件を決める。共通の不存在を「共通メカニクス」にしない。条件・数量を採用していないtokenは「関係の骨格が共通」と説明し、完全同一と書かない。

相違は片側だけの確認済みtoken、未知は調査状態で別表示する。Compareで未知をDistinctへ入れない。因果図・説明文の各要素から原レコードと根拠へ到達可能にする。未検証の例示作品名や著者意図を自由生成しない。局所の距離寄与を、UMAP座標そのものの説明と混同しない。

### 調査範囲・性能・アクセシビリティ

補助情報に固定した調査対象game数、第1段階の到達状態別game数、判明したvariant数、profile成立数、射影成功数、除外理由を表示する。未調査作品はvariant数自体が不明なので、全カタログgame数をeligible variantの分母へ使わない。年代/platform別の調査対応表を折りたたんで示し、コードが読める時代・機種への偏りを確認できるようにする。複数platformの作品は重複計上規則を注記する。

初期性能の検証対象は最大2,000variant、PC 1440px、モバイル390px/320px。これはサポート上限の実測ではなく試験規模。距離計算・射影はブラウザで行わない。全点を毎フレームDOM化せず、画面内のみ描画し、画像読込を可視範囲に限定する。密集時は選択・hover以外のラベルを省略する。

試験環境を固定し、継続パンのフレーム間隔p95が33ms以内、選択から詳細の表示までp95が200ms以内（既読ローカルデータ、遷移アニメーション時間は別）を暫定目標にする。未達なら画像・ラベル量を減らし、結果と条件を記録する。巨大なpairデータの全読込を初期表示の条件にしない。

検索・一覧・variant選択・Nearestからキーボードで全点に到達できるようにする。canvasだけで操作対象を隠さず、選択情報をDOMと適切な読み上げで提示する。詳細/Compare終了時は起点のfocusへ戻す。色以外に輪郭とテキストを使い、モーション低減では即時切替。Helpの既存キーを重複させず、新規ショートカットは実装時に一覧へ登録する。

### 検証用固定例と受入条件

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

## 参考

- [既存星図の仕様](README.md)と[設計判断](DESIGN.md)。
- [UMAPのパラメータ](https://umap-learn.readthedocs.io/en/latest/parameters.html)：局所・全体構造と射影パラメータ。
- [UMAPによるクラスタリング](https://umap-learn.readthedocs.io/en/latest/clustering.html)：射影の密集・分離の解釈上の限界。
