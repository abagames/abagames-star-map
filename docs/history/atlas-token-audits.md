# Atlasのtoken点検（2026-10-23〜2026-11-06）

2026-12-11に、ルートにあった2つの点検（`atlas-token-audit.md`、`atlas-omission-audit.md`）を1つにまとめた。本文は各時点のまま。見出しは1段下げた。今の仕様は[Atlasの仕様](../atlas-spec.md)にある。

| 章 | 日付 | 内容 | 主な著者の判断 |
| --- | --- | --- | --- |
| [不適切な要素と自明な要素](#atlas-token点検不適切な要素と自明な要素) | 2026-10-23（追補 10-23・10-24・11-05） | 実装の都合・自明な重複・ありふれた要素を含むtoken | 処理順の`timing=sequence`を外す（tokens-0.5）、他の役を持つ実体のtarget役（tokens-0.6）、回復・やり直しの慣習を外す（tokens-0.7） |
| [特徴的な要素の見落とし](#atlas-token点検特徴的な要素の見落とし) | 2026-11-06 | 著者のメカニクスタグ（2023年）を基準に、tokenが表せていない要素 | 操作の目的とMechanic tags（tokens-1.0）、目的の言い直しを数えない（tokens-1.1）、`key_range`（tokens-1.2）、個別の記録の直し |

## Atlas token点検：不適切な要素と自明な要素

2026-10-23。著者の依頼（「今まで議論してきたような、不適切な要素、自明な要素の問題が無いか、KB全体を確認できるか」）で、Atlasが比較に使う第1段階の記録とtoken（feature `stage1-core-sets-v1/tokens-0.4`、523 variant）を点検した。KBの文章ページ（原則・著作など）は範囲外とした。

試行3の確認中に見つかった問題は4種類だった。

1. 実装上の都合：jsgame256のやり直し
2. 自明・重複：入力と操作、アイテムの取得と資源変換
3. ありふれた要素
4. 語彙の意味のずれ：`timeout`、種別timeの状態、取得を表す`destroy`

この4つの観点で、全tokenを機械的に洗い出し、件数の多いものから原資料の記録の行を読んで確かめた。記録・生成物・ビューアは、この点検では変えていない。

「事実」は記録と生成物から数えた値、「解釈」はエージェントの読み、「判断事項」は著者に決めてもらう点を示す。

### まとめ

| # | 問題 | 規模 | 推奨 |
| --- | --- | --- | --- |
| 1 | `timing=sequence`（表示「Order matters」）の中身が1フレーム内のプログラムの処理順 | 254 variant（49%）。記述255行中252行が処理順 | Atlasのtokenから外す（記録は変えない） |
| 2 | プレイヤーが取得するアイテムの役割がresourceのとき、「The player destroys a resource」になる | 60 variant | 表示と名前の扱いを、collectibleの取得と同じにする（原資料の確認つき） |
| 3 | プレイヤーの実体が持つtarget役から「A hazard destroys a target」などが生じる | 「A hazard destroys a target」だけで125 variant | 表示の改善を検討。token定義（案d）は変えない |
| 4 | 自明な重複（操作の種類、状態の存在、得点のきっかけ） | 構造的に全体 | 名前では対処済み・一部残り。距離での二重の数え方は現行のまま |
| 5 | ほぼ全作品が持つ要素 | 90%以上が7種類 | 現行のまま（名前からは除外済み） |
| 6 | `timing=duration`に、遊びの時間と内部カウンターが混在 | 189行 | 記録側の見直し候補（BACKLOG） |
| 7 | 内部の計時（敵の出現間隔など）が「The game changes a timer」に入る | 111 variant | 現行のまま（実際の制限時間と区別できない） |

### 1. 実装上の都合：`timing=sequence`（推奨：Atlasから外す）

**事実**
- Space/Timeの`timing=sequence`は、記録の`time.data.timing_dependencies`のうち、categoryが`sequence`の行から作られる。
- 523 variant中254が持つ。
- 記述255行のうち252行が、1フレーム内の処理順の説明だった。例：
  - 「stage→field→ship→bonus→shotの更新順」（2作品）
  - 「壁生成/先行加点→壁移動/描画→player移動/…→倍率表示」（UD CAVE）
  - 「floors match before balls transition」
  - 「point movement/new red draw before all line endpoint scroll and collision」（CROSS LINE）
- [データ方針](../../games/mechanics-data-plan.md)は、`timing_dependencies`のcategoryの語彙に`sequence`を挙げるだけで、プレイヤーに順番が問われる規則か、処理の順かを定めていない。
- 調査では、同じフレームに起きる出来事の前後を確かめた結果を、この欄に記録してきた。

**解釈**
- 処理順は、記録の正確さを支える情報として有用である。しかし、プレイヤーが体験する規則の特徴ではない。jsgame256のやり直しと同じく、実装の都合が比較に入っている。
- 49%の作品が持つため、名前には出ない（全体の30%以上の要素は名前から除外）。距離では、これを持つ作品どうしを少し近づけている。

**影響の試算**
- このtokenを外すと、似ている作品3本が変わるのは523中64（12%）。3本の重なりの平均は0.96。

**判断事項**：Atlasのtokenから外すか（feature `tokens-0.5`、記録は変えない）。プレイヤーに順番が問われる規則（例：入力の順番、`temporal_mode`の`sequence_sensitive`）は別の欄にあり、影響しない。データ方針で`sequence`の意味を明確にするかは、KB保守として別に判断する。

### 2. resource役の取得（推奨：表示と名前をcollectibleと同様に）

**事実**
- 「The player destroys a resource」は60 variantが持つ。
- 抜き出した行は、コイン・ドット・ボーナスの取得だった（GRAVELER: coin-recovery、MONJUM: coin-collect、ZOOM IO: bonus-contact、CLEAN ROBO: collect-garbage、LEFT RIGHT HAND RULE: collect-dot）。
- きっかけは衝突45、回収5、接近4。

**解釈**：取ったものが、collectibleではなくresourceの役割で記録されている場合で、試行3の判断9と同じ問題である。ただし、resourceの除去には、取得以外（資源の消費・破壊）も含まれうる。

**判断事項**：
- 60件の行を原資料で確かめた上で、取得であれば表示を「The player picks up a resource」にする。
- 名前を選ぶとき、取得の観点に含める。

### 3. 役割の分割による誤解（推奨：表示の改善を検討）

**事実**
- 1つの実体が複数の役割（例：player＋target）を持つと、役割ごとにtokenを作る（試行1の著者判断、案d）。
- 「A hazard destroys a target」（125 variant）は、行の多くが「危険物がプレイヤーを倒す」だった（DRUNK TILT: wall-hit、YOU HAVE ONE SHOT: bullet-hits-player、Blasnake: head-fatal）。
- 同じ行から「A hazard destroys the player」も作られる。

**解釈**：tokenの定義としては意図どおりである。ただ表示だけを見ると、プレイヤー以外の標的が壊されるように読める。

**判断事項**：表示で役割の重なりを示すか。例えば、プレイヤーと同じ実体から作られたtarget役のtokenには「(the player as a target)」を添える。token定義は変えない。

### 4. 自明な重複（現行のまま、一部は名前で対処済み）

**事実**（記録の作り方から構造的に生じるもの）
- 入力の対応（例：「Hold to attack」）を持つ作品は、操作の種類（「Can attack」と「Attack by input, …」）も必ず持つ。
- 「〜が状態Xを変える」相互作用を持つ作品は、必ず「Tracks X」を持つ。例：multiplierを変える103作品はすべて「Tracks multiplier」を持つ。
- 得点のきっかけ（「Scores by collecting」）と作用（「Collecting causes scoring」）は、29作品で同時に現れる。
- アイテムの取得と資源変換は、110作品中95作品で同時に現れる。

**対処済み**：名前では、入力と操作、取得と資源変換を、それぞれ1つの観点として扱う（試行3の判断の反映3・9）。

**残り**
- 名前では、得点のきっかけと作用の重複が残る（例：「Reaching a threshold causes scoring / Scores at a threshold」）。
- 距離では、同じ出来事を2つ以上のtokenとして数えている。

**解釈**：距離での重複は試行1で定めたtoken定義の性質で、全作品に同じように効く。「Tracks X」の要素をまとめて外すと、似ている作品3本が69%の作品で変わる（試算）。「Tracks multiplier」（44%）のように意味のある要素も含まれるため、まとめて外すのは勧めない。

**判断事項**：名前で、得点のきっかけ（Scoring）と、`trigger_op=…|score`（Interactions）を1つの観点として扱うか。

### 5. ありふれた要素（現行のまま）

**事実**：90%以上の作品が持つ要素は7種類。

| 要素 | 割合 |
| --- | --- |
| Real time | 99% |
| Time runs without input | 98% |
| 2D space | 96% |
| Tracks score | 95% |
| The playfield has edges | 94% |
| Tracks position | 93% |
| Continuous space | 89%（参考） |

- 名前では、全体の30%以上の要素を除外済み。
- 距離から9割以上の要素を外すと、似ている作品3本が37%の作品で変わる（試算）。
  - Space/Timeのカテゴリがほぼ空になり、比較に参加するカテゴリの数が変わるためである。

**解釈**：これらは、ほとんどの作品で同じ値の共通部分として距離を一様に縮めている。並びへの影響は、上の試算の大きさほど本質的ではない。外すと、まれな値（ターン制、3Dなど）の作品を区別する手がかりも失う。

**推奨**：現行のまま。

### 6. `timing=duration`（記録側の見直し候補）

**事実**
- 189行のうち、処理順の語を含む記述は62行。
- 遊びの時間を述べる行がある：「早く拾うほど点が大きい」（downward）、「この間に別の色を壊すと倍率が上がる」（SPEED BARRIER）。
- 内部カウンターを述べる行もある：「被弾60、毎frame描画前--」（ORBIT GRAZER）、「shotは2 tickごと」（SIDE SHOT BOOSTER）。

**解釈**：内部カウンターの多くは、無敵時間・連射間隔などプレイヤーが感じる時間でもあり、一律には外せない。

**推奨**：KB保守の候補として、durationの行を「遊びの時間」と「実装の計時」に分けるかを判断する。Atlasは現行のまま。

### 7. 内部の計時（現行のまま）

**事実**
- 「The game changes a timer」（`interaction=none|modify_state|state:time`）は111 variant。
- 敵の出現間隔（DARK SORT: spawn-timer、JUMP ON: enemy-spawn-clock）や爆発までの時間（FLIPBOMB）のほか、実際の制限時間（CircleCycle: time-left 5000）も含む。

**解釈**：tokenからは区別できない。出現の間隔は難易度・テンポを決める規則でもある。

**推奨**：現行のまま。

### 問題がなかったもの

- 「A loss does not end the run」（282 variant、54%）：残機を失っても続く、倍率が下がるだけ、など。いずれも遊びの規則だった。
- 衝突・回収・接近による得点・破壊の主要な相互作用（「The player scores」「A projectile destroys a target」など、件数上位40種）：表示と記録の行の内容は一致していた。ただし2・3の表示上の問題は除く。
- 「The game destroys a target / hazard」（画面外に出た物の後始末）：試行2で著者が現行のままと判断した項目で、今回も変えない。
- やり直し・初期化の語を含む行（51 variant）：jsgame256の5作品以外は、残機制の復帰（restart-life 36行）、ステージの再設定、倍率のリセットなど、遊びの規則だった。

### 判断事項の一覧

1. `timing=sequence`をAtlasから外すか（推奨：外す）。
2. resource役の取得60件を原資料で確かめ、表示と名前の扱いをcollectibleと同じにするか（推奨：する）。
3. 役割の分割から生じたtarget役のtokenに、表示で注記を付けるか。
4. 名前で、得点のきっかけと得点の作用を1つの観点にするか。
5. `timing=duration`の行の分け方と、データ方針での`sequence`の意味を、KB保守の候補（BACKLOG）にするか。

### 不適切・自明：方法

集計スクリプトは作業用に一時的に作ったもので、リポジトリには入れていない。

- 全tokenの出現率を数えた。
- 異なるカテゴリのtokenの組で、一方を持つ作品の95%以上が他方も持つ組を、件数15以上で抜き出した（76組）。
- やり直し・初期化の語、得点を0にする効果を検索した。
- `timing`の記述を、処理順の語（before/after、→、更新順など）で分類した。
- 件数上位40種の相互作用tokenについて、作品をランダムに選んで記録の行を確かめた。
- tokenを外したときの影響は、生成器の距離関数と近傍の順位付けをそのまま使って試算した。

### 判断の反映（2026-10-23）

著者は5項目すべてを推奨どおりとした（「1. 外す 2. する 3. 付ける 4. する 5. する」）。

1. **`timing=sequence`を外した**：生成器0.5.0、feature `tokens-0.5`。記録の255行はtokenにせず、manifestの`timing_sequence_rows_excluded`に数を残す。
2. **resource役の取得**：65行（60 variant）を記録で確かめた。
   - 約85%（55行）は取得だった（コイン・ゴールド・ボーナス・ドット・空気タンクなど）。
   - 残りは取得ではなかった：復帰時の後始末（ZIG SABER）、体当たり・切断（NO BULLET NO DEATH、COMET SLASH、Mu-cade）、着地（Burger Stack、TEETER）、爆破（TT FENCE）など。
   - tokenからは区別できないため、表示は「The player removes a resource (mostly pickups)」とした。名前を選ぶときは取得の観点に含める（clusters `clusters-0.5`）。
   - 取得の多くは対象がcollectibleとresourceの両方の役割を持ち、同じ行から両方のtokenが作られている（3と同じ、役割の分割による）。
3. **「(the player)」の注記**：生成器が、プレイヤーの実体の別の役割から作ったtokenに印を付けるようにした（`features.json`の根拠に`player_entity`、`variants.json`に`player_entity_tokens`）。
   - 該当は155 variant、748 token。多い順に「A hazard destroys a target」57、「A target scores」52、「A target destroys a target」32、「A target picks up…」31。
   - ビューアは、詳細の似ている理由・規則の構造・Compareで、その作品の記録でこの印だけのtokenに「(the player)」を添える。
   - 群の名前とカードでは、群内の保持作品の半数以上が該当するとき添える（例：「A target scores (the player)」）。
4. **得点のきっかけ**：名前を選ぶとき、`score_trigger`と`trigger_op=…|score`を1つの観点として扱う。
5. **BACKLOG**：`sequence`の意味の明確化と、`duration`の分け方を、「Verification and coverage」に候補として加えた。

**作り直し後の値**
- 群：細かい段36（確か26）、中間46（15）、粗い段38（16）
- 規則の量と孤立度の相関：ρ=0.088
- 射影の近傍一致（seed 42）：k=3で0.419、k=10で0.364
- 試行1〜3の報告の数値は、それぞれの時点の版のまま。

**検査**
- `tests/atlas-build.py`に、`sequence`行の除外、`player_entity`の印、得点のきっかけの観点の固定例を加えた。
- `tests/mechanics.cjs`に、詳細での「(the player)」の表示と、resourceの表記を加えた。群のIDに依存していた直接リンクの検査は、確かな群をデータから選ぶようにした。


### 追補：規則によるプレイヤーの除去（2026-10-23）

**事実**
- 「The game destroys the player」（`interaction=none|destroy|player`）は24作品にあった。23行がstate_thresholdをきっかけとしていた（画面外に落ちる・出る、足場を失う、囲まれる、燃料・エネルギーが切れる、照合に失敗する）。
- 24作品はすべて、失敗で終わる終了条件も持っていた。内訳はplayer_exit 16、collision 10、objective_failure 5、resource_depleted 4で、1作品が複数を持つことがある。
- 記録の上では、終了条件の行がこの除去の行を参照している例は0件だった。2つは別々の規則として記録されている。
- 例外：Burger Stackの行（serve-burger）は、注文どおりに完成させて出したときに積み上げた物を除去する処理で、失敗ではない。

**著者の判断**：「修正せよ」（2つの案を両方とも採用）

1. **表示**：「The player is removed by a rule (falling out, being boxed in, …)」とした。Burger Stackの例にも合うよう、「lost」ではなく「removed」にした。
2. **名前**：名前を選ぶとき、この要素と失敗で終わる終了条件（`termination=…|failure|…`）を1つの観点として扱う（clusters `clusters-0.6`）。
   - 作り直した後、群の構成と名前に変化はなかった。この要素を名前に使うh0.50-16では、失敗で終わる終了条件が、もともと名前に入っていなかった。
   - 距離では、これまでどおり両方を数える。

**検査**：`tests/atlas-build.py`に、この観点の固定例を加えた。

### 追補：時間の難度変化とtarget役（2026-10-24）

著者の問い：「Timer decreases over play が付与されているゲームは本当にタイマーを減らしているか？ また A weapon destroys a target は当たり前では？」。調べた結果に3案を示し、著者は推奨どおり「(a)(b)(c)」とした。

**事実（直す前）**
- 「Timer decreases over play」（`difficulty=decrease|state:time`、72 variant）の対象は、約8割が次の出現までの待ち（出現間隔）だった。残りは効果の継続時間（無敵・power・爆発）、時間制限（B MATH、DRAFT LINE）など。タイマーが減るのではない。
- 「increase」側（26 variant）も、27行のうち25行は待ちが短くなる変化だった（記録者が「頻度が上がる」の意味でincreaseとしていた）。同じ現象が2つのtokenに分かれていた。2行は経過時間ticksそのものをtargetにしていた。
- 「A weapon destroys a target」（99 variant）は、95 variantで同じ行から「A weapon destroys an enemy / a hazard」なども作られていた。`target`役は作用を受ける物に広く付く補助の役で（557実体、82%は他の役も持つ）、役ごとにtokenを作る規則（試行1、案d）が重複を生んでいた。target役のtokenは全体で1,684件が重複していた。

**反映**
1. **(b) 記録**：[記録方針](../../games/mechanics-data-plan.md)に、directionはtargetの値の向き（time分類では、待ち・間隔・継続時間の長さの向き）と定義した。原資料を読み直し、25行をdecreaseにし、ticksをtargetにしていた2行を変わる値へ付け替えた（COMMANDMISSILEは算出値の発射間隔を状態に加えてdecrease、PONGPECTORはball数のincrease）。DANCE ON RADARの間隔は詰まっては戻るのでcycleにした。一覧は[メカニクス記録の索引](../../games/mechanics/README.md)の2026-10-24の項。
2. **(a) 表示**：time分類の難度変化を「Waits and durations get shorter over play」（longer、cycle、adaptも同じ形）と表示する。
3. **(c) token**：役を単独の役に分けるとき、実体が他の役も持つなら`target`を外す（生成器0.7.0、feature `tokens-0.6`）。targetだけの実体は残す。役の集合をそのまま使うtoken（資源変換・役の変化）は変えていない。

**作り直し後**
- `difficulty=decrease|state:time` 94 variant、`increase|state:time` 0、`cycle|state:time` 1。
- 「A weapon destroys a target」は4 variant（targetだけの実体）。
- 「(the player)」の印が付くtokenは155 variant・748件から34 variant・201件に減った。多くは「A hazard destroys the player」など、直接の形になった。
- 似ている作品3本：522中88で変わった（重なりの平均0.94）。
- 群：細かい段33（確か26）、中間43（10）、粗い段40（15）。中間の段の確かな群が15から10に減った。

**検査**：`tests/atlas-build.py`にtarget役の扱いの固定例を加え、「(the player)」の印の固定例を別の役（shield）で作り直した。`tests/mechanics.cjs`に時間の難度変化の表記を加え、「(the player)」の表示の検査を規則の構造で行うようにした。

### 追補：回復・やり直しの慣習（2026-11-05）

著者の問い：「noiz2sa の近くに Labyracer があるのが意外だが、これは妥当？」。エージェントは、近さの主な原因が「ミスの後の一時的な無敵」のtokenであることを示し、同じ種類のtokenの洗い出しを勧めた。著者は「おすすめで進めよ」とした。生成器・生成物・記録は、この点検では変えていない。

**事実（feature `tokens-0.6`、521 variant）**
- Labyracer–Noiz2sa（endless）の距離は0.561。相互作用の距離は0.886で、Labyracerと他の全作品の中央値0.929と大差がない。近さを作っているのは、役の変化（0.5、Labyracerの中央値1.0）、得点（0.5、中央値1.0）、進行（0.33）、入力（0.5）だった。
- 役の変化で共有していたのは`transition=-{target}+{}`と`-{}+{target}`の2つ。521 variant中25〜26しか持たない珍しいtokenで、Labyracerではミスの後90 tickの間、Noiz2saでは被弾の後invCntの間、自機が当たらなくなる行から作られていた。
- 全tokenについて、根拠の行の文章に無敵・復帰・再開・再出現などの語がある割合を数えた。この種類の行が根拠の4割以上を占めるtokenは、上の2つ（各約半数）と、件数3〜5の小さな4つだけだった。慣習はこの2つのtokenに集まっている。
- **A：プレイヤーの、ミス・出現の後の無敵**。2つのtokenの行のうち、プレイヤーの実体の行は29行。そのうち次の10 variant・20行が該当する：Noiz2sa（2 variant）、Gunroar（4）、A7Xpg、Labyracer、Hopway（死亡中と得点表示中を含む）、BADDALION（出現後60 tick）。
  - Titanion（3 variant・6行）の行は「respawn又はCLASSIC beam無敵」で、復帰の無敵と遊びの仕組み（CLASSICのbeam）が1行に混ざっている。
  - LaserShieldの2行は、ボタンで張る盾という遊びの仕組みなので該当しない。
- **B：敵・弾の出現や発射の直後の猶予**（`transition=-{}+{hazard}`）。9行あり、遊びの仕組みと演出が混ざっている。
  - 仕組みに近いもの：SIDE SHOT BOOSTERの爆弾の飛行、CRISS CROSS BOMBの爆発の広がり、HOARD SPOUTの火花の成熟。
  - 予兆の演出に近いもの：PINCER ATTACK、DIE IN EXTENDING、PARALLAXIA、PARSEC47の弾の成熟、Blasnakeの出現の点滅。
  - Labyracerの敵の行は「出現120 tick、または煙による気絶」で、猶予と遊びの仕組み（煙）が1行に混ざっている。

**影響の試算**（生成器の距離関数と近傍の順位付けをそのまま使い、行単位で除外した。jsgame256のやり直しと同じ方式）
- Aの20行を外す：似ている作品3本が変わるのは521中24（重なりの平均0.98）。Labyracer–Noiz2saは0.64になり、Noiz2saはLabyracerの3本から外れる。Titanionの6行を含めても、3本の変化は同じだった。
- 代わりにLabyracerとPARSEC47が近づく（0.524→0.445）。今度はBのtokenの一致が効く（Labyracerの敵の出現・気絶と、PARSEC47の弾の成熟・消去）。
- AとBの両方（29行）を外す：3本が変わるのは39（重なりの平均0.97）。それでもLabyracerの最近傍はPARSEC47（0.524）のままだった。得点（chain型の倍率と破壊での得点、PARSEC47とは距離0）・進行・入力の一般的な一致が残るため。

**解釈**
- Aは、jsgame256のやり直しや処理順（`timing=sequence`）と同じく、遊びの設計ではなく、ミスの後を公平にするための慣習である。珍しいtokenなので、持つ作品どうしを強く近づけている。外す理由はこれまでの判断と揃う。
- Bは、予兆として読める猶予が遊びの一部である作品もあり、tokenからも行からも機械的には分けられない。
- Labyracerの近さは、慣習だけでは説明しきれない。中心の相互作用に対応する作品がなく、全作品と0.5〜0.6離れているため、一般的な一致が最近傍を決める。慣習を外しても、「似ている作品」は射撃ゲームのままになる。

**判断事項**
1. Aの20行をAtlasのtokenから外すか（推奨：外す。記録は変えない。生成器の除外表に行単位で加え、feature `tokens-0.7`）。Titanionの6行は、記録の行を「respawnの無敵」と「CLASSICのbeamの無敵」に分けてから、復帰の側だけを外すか（推奨：分けて外す）。
2. Bは現行のままにするか（推奨：現行のまま。Labyracerの敵の行は、出現の猶予と煙の気絶を記録で分けるかを、KB保守の候補にする）。
3. 近い作品がない作品の扱い。最近傍の距離が大きい作品（例：0.5以上）では、詳細の「似ている作品」と群のカードに「近い作品なし（共通は一般的な要素）」と示すか。群に弱く属する作品の表示も同じ考え方で扱える。

**著者の判断（2026-11-05）**：「推奨で進める。近い作品が無い場合は近い作品なしと表示。共通は一般的な要素、という記載は不要」

1. **Aを外した**：生成器0.8.0、feature `tokens-0.7`。13 variant・26行を`RECOVERY_INVULNERABILITY`として行単位で除外し、manifestの除外一覧に残す（記録は変えない）。
   - Titanionは先に記録を直した。原資料（player.d）では、撃墜後の不在と復帰後240フレームの無敵は3モード共通で、CLASSICだけBの捕獲beamの間とbeamを戻した後120フレームも無敵になる。CLASSICにbeamの無敵の2行（beam-target-off/on）を加え、元の2行は3モードとも復帰の無敵の記述に直した。外すのは復帰の行だけで、CLASSICのbeamの行は残る。
   - 作り直し後：似ている作品3本が変わったのは521中24。Noiz2saの近傍はPARSEC47・Titanion・rRootageになった。Labyracerは中間の段でNoiz2sa・PARSEC47の群を離れ、BOUNCY BALLS・Blasnake・DIE IN EXTENDINGとの確かな群に入った。群は細かい段33（確か26）、中間43（13）、粗い段39（14）。
2. **Bは現行のまま**。Labyracerの敵の行（出現の猶予と煙の気絶）を記録で分けるかは、KB保守の候補にした（BACKLOG）。
3. **「近い作品なし」の表示**：生成器は近傍ごとに`close`（距離が`close_limit`未満か）を出すようにした。しきい値は未確定（下記）で、ビューアはまだ変えていない。
   - 試算では、例に挙げた0.5だと521中208（40%）が「近い作品なし」になる。最近傍の距離の中央値は0.467。0.55で114（22%）、0.6で54（10%）、0.65で16（3%）、0.7で6（1%）。
   - Aを外した後のLabyracerの最近傍はPARSEC47（0.445）で、中央値より近い。どのしきい値でも、Labyracerは「近い作品なし」にはならない。
   - **しきい値**：著者は0.6とした（「0.6」）。`CLOSE_LIMIT = 0.6`。521中54（10%）が「No close games」、3本のうち1,309本が表示される。特徴・距離・配置・群は変わらない。ビューアは近い作品だけを詳細と地図の線に出し、1件もなければ「No close games」とだけ表示する（「共通は一般的な要素」などの補足は付けない）。


## Atlas token点検：特徴的な要素の見落とし

2026-11-06。著者の問い「こういった特徴的な要素の見落としを、ゲーム全体に対して検証する手段はあるか？」と、その後の指示（「進めよ」）による。対象は feature `stage1-core-sets-v1/tokens-0.9`、521 variant。記録・生成器・生成物・ビューアは、この点検では変えていない。

[atlas-token-audit.md](#atlas-token点検不適切な要素と自明な要素) は、不適切な要素や自明な要素を見つけて**削る**側の点検と、その反映の記録である。この報告は逆向きで、作品の特徴がtokenに**届いていない**ものを探す。

「事実」は記録・生成物・著者のタグから数えた値、「解釈」はエージェントの読み、「判断事項」は著者に決めてもらう点を示す。

### きっかけ：TAPE JとBOX SNAKE

**事実**
- 2作品は「ホールド中は先端が伸び、離すと末尾が自動で追いつく」という同じ芯を持つ。Atlasでの距離は0.900で、TAPE Jから見てBOX SNAKEは520件中195位だった。
- 同じ伸縮を、TAPE Jの記録は`move`、BOX SNAKEの記録は`manipulate`と分類していた。InputとActionsで共有するtokenは`signal=hold`だけである。
- Actionsのtokenに使われるのは、操作の分類（`category`）と`continuous`・`automatic`だけである。effects（何をどう変えるか）とconditions（`!input.isPressed`など）はtokenにならない（[build-atlas.py](../../scripts/build-atlas.py) の`TOKEN_DEFINITIONS`）。
- 試算で、BOX SNAKEの伸縮を`move`に読み替えると、距離は0.754（約18位）になった。残りの差は、相互作用（砲台・弾・ボールと、地形・火）、空間（wrapと強制スクロール）、得点の違いによる。

**解釈**：直接の原因は、同じ仕組みが調査者によって別の分類に入ったことである。背景には、伸縮を表す語が語彙にないことがある。

### 手段の検討

3つの方法を試した。

1. **記録の構造による指紋（不採用）**。操作のeffectsを「入力の状況（ホールド中・離している間・自動）×操作×対象の状態の分類」として取り出し、分類語に依存しない指紋を作った。
   - TAPE JとBOX SNAKEで共有したのは「ホールドで位置が変わる」「ホールド中と離した後に同じ種類のものが変わる」の2つだけだった。後者は103 variantが持つ。
   - 指紋が近いのにtokenで遠い組は444組あった。上位は「ホールドで速度が変わる」のような一般的な一致ばかりだった。
   - 状態の分類が粗く（伸びる長さが`position`・`charge`・`body_size`に散る）、「体が伸びる」ことは構造としては残っていない。
2. **記録内の識別子と式の語（不採用）**。操作・状態・実体の名前と式の英単語で指紋を作った。
   - 近い組の大半は題材の名詞（missile、wall、turret）による一致だった。
   - TAPE J–BOX SNAKEの類似度は0.064で、`retract`・`head`の共有にとどまった。
3. **著者自身のタグとの突き合わせ（採用）**。下記。

**解釈**：記録だけから見落としを発見するのは、記録の欄の粗さと題材の語に阻まれる。「似ている」の外部の基準が必要である。

### 外部の基準：著者のメカニクスタグ

**事実**
- 著者は2023年に、自作のアクションミニゲームを、自機・武器・障害物・フィールド・規則・操作の種類ごとにタグで分類した。リポジトリは [action-mini-game-mechanic-tags](https://github.com/abagames/action-mini-game-mechanic-tags) で、点検にはcommit `f2a12bdf2b75bfdb5f1424af9edf9bc653432170`（2023-03-04）を使った。
- 点検の時点では、このリポジトリは [sources/repositories.md](../../../sources/repositories.md) に一覧として載っているだけで、タグの中身はKBになかった。著者の判断（下記）で、タグの元データ（`src/*.csv`）の固定した写しを [sources/mechanic-tags-2023.md](../../sources/mechanic-tags-2023.md) に記録した。点検はこの写しを読む。
- タグは110種類、タグの付いた作品は159で、すべてAtlasの比較できるvariantに対応した。
  - 作品は、プレイURLの完全一致、次に題名の完全一致でカタログと照合した。PAKU PAKUとTHUNDERは、カタログのURLがitch.ioのもので、題名で一致した。
  - 1作品に複数のvariantがある場合は、Atlasが最初に挙げるvariantを使った。
- `on_holding_extend`（「物を伸ばし、広げる」）は、GROWTH・TAPE J・PIN CLIMB・SCAFFOLD・TAPPUMP・B BLAST・TWIN P・T PUNCH・M JAMMING・SQUARE BARの10作品に付いている。BOX SNAKEは含まれない（タグの作成より後に作られた可能性があるが、未確認）。

#### 見落とし：方法
3作品以上が付いたタグ（72種類）ごとに、次を測った。

- 同じタグの作品どうしの、tokenによる平均距離
- 1つのtokenでタグの作品を言い当てたときの最良F1（母集団はタグの付いた159作品）
- 無作為に選んだ同じ大きさの群（2000回、乱数の種は群の大きさ）と比べた、それぞれの偶然の割合（pw：同等以上に近い群の割合、pb：同等以上のF1を得る群の割合）

pwとpbがともに0.05を超えるタグを、tokenがタグを表せていないものとした。スクリプトは [scripts/audit-omissions.py](../../scripts/audit-omissions.py)（標準ライブラリのみ、何も書き込まない）。同じ入力から同じ結果を出すことを、2回の実行で確かめた。

#### 結果

**事実**
- 159作品間の平均距離は0.853。
- 72タグのうち37タグは、近さでも1つのtokenでも、無作為な群と区別できなかった。
- 判定の境界（pwかpbが0.04〜0.05）に5タグある：on_holding_rotate、on_got_item_reverse_state、player_inverted（以上は表せている側）、player_scaffold、weapon_ray（表せていない側）。最初の試行（500回）では、この5つの判定が入れ替わっていた。

表せていない37タグを、タグの内容で分けた（分け方は解釈）。

| 群 | タグ（作品数） |
| --- | --- |
| 操作の型（10） | on_holding_stop（7）、on_holding_thrust（10）、on_holding_avoid（3）、on_pressed_reverse_state（13）、on_pressed_fall（3）、on_pressed_attack（4）、on_pressed_jump_into_another（4）、on_got_item_spawn（4）、on_got_item_power_up（6）、on_tapped_location_locate（3） |
| 規則（7） | rule_physics（14）、rule_chain（7）、rule_time_limit（8）、rule_geometry（3）、rule_pass_through_gap（5）、rule_proximity_bonus（5）、rule_classify（3） |
| 自機・敵・武器のふるまい（6） | obstacle_chase（4）、player_automatic（4）、player_reflect（7）、player_scaffold（3）、weapon_auto_aiming（4）、weapon_ray（3） |
| 空間・形（11） | field_1D（8）、field_lanes（7）、field_pins（8）、field_connected（4）、field_press（3）、field_rotate（3）、field_gravity（5）、player_bar（5）、player_limited_vision（4）、obstacle_fall（5）、obstacle_well_up（5） |
| 題材（3） | field_space（5）、field_weather（5）、field_water（4） |

表せている35タグは、言い当てやすい順に on_sliding_move、on_pressed_shoot、on_pressed_jump、on_holding_shoot、field_bottomless、weapon_explosion などである。どれも入力と操作の組（例：`signal>action=press>attack`）か、珍しい相互作用で言い当てられる。

`on_holding_extend` は、判定では表せている側に入るが、実質は表せていない。pbは0.02だが、効いているのは`transform`の3作品（GROWTH、PIN CLIMB、T PUNCH）だけで、近さ（pw 0.20）では偶然と区別できない。近傍3本に同じタグの作品が入るのは10作品中1作品だった。

#### 操作の型での分類の揺れ

**事実**：タグの作品が持つ入力と操作のtoken（`signal>action=…`）の操作の側の内訳。

| タグ | 作品数 | 操作の分類 |
| --- | --- | --- |
| on_holding_extend | 10 | manipulate 5、transform 3、move・place・accelerate 各1 |
| on_holding_thrust | 10 | move 5、accelerate 3、rotate 2 |
| on_holding_stop | 7 | move 3、attack 2、accelerate・place 各1 |
| on_holding_rotate | 7 | move 3、rotate 3、transform・accelerate 各1 |
| on_pressed_reverse_state | 13 | manipulate 4、move 4、rotate 3、select 1 |
| on_pressed_jump_into_another | 4 | move 3、attach 1 |

1作品が複数の操作を持つため、合計は作品数を超えることがある。on_holding_extendとon_holding_rotateは、判定では表せている側だが、揺れの例として載せた。

**解釈**
- TAPE J–BOX SNAKEで見つかった揺れは、伸縮に限らず操作の型全般で起きている。たとえば「ホールドで推進する」を、調査者は「動かす」（move）とも「加速する」（accelerate）とも記録している。
- 著者のタグは、何のための操作か（推進する、止まる、伸ばす）を表している。記録の分類は、動きの種類（move、accelerate）を表している。2つの分け方の軸が一致していない。

#### 記録の側の不一致：field_1D

**事実**：著者が1次元のフィールドとした8作品のうち、Atlasで`dimensions=1d`を持つのはPAKU PAKUとCHARGE BEAMの2作品だけだった。残りの6作品（PORTAL J、PHOTON LINE、LASER FORTRESS、GRENADIER、PUMP PRESS、BAMBOO）は、記録の`space.data.gameplay_dimensions`（遊びの次元。描画の次元`rendering`とは別の欄）が`2d`である。2dは全体の96%が持つため、tokenから外している。

**解釈**：記録方針はすでに遊びの次元と描画の次元を分けている。それでも6作品が2dになったのは、調査者が自機以外の動き（弾・敵・跳躍）も含めて次元を判断したか、著者の「1次元」（自機の動きが1本の線に限られる）と定義が違うためと考えられる（未確認）。

### 限界

- タグは2023年3月時点の分類で、対象は159作品（521 variantの約3割）である。それ以後の作品（BOX SNAKEなど）は含まれない。
- タグは網羅的とは限らない。仕組みを持つのにタグがない作品があれば、言い当ての精度は低く出る。
- 作品数3〜5のタグは、無作為な群と区別する力が弱い。「区別できない」は「表せていない」の強い証拠ではない。
- タグの意味は、著者の説明文とエージェントの読みによる。37タグの群分けは解釈である。
- 題材のタグ（宇宙、天候、水）は、規則を比べるAtlasの範囲外と考えられる。

### 判断事項

1. **Atlasが表すべきタグの範囲**。操作の型・規則・ふるまい（23タグ）は表すべき見落とし、題材（3タグ）は範囲外、とするか。空間・形（11タグ）をどうするか。
2. **表し方**。次の案がある。
   - (a) 著者のタグを、そのままAtlasの新しいカテゴリにする。著者自身の分類で確かだが、タグのない362 variantには値がなく、比べられない。
   - (b) 記録の語彙に、操作の目的の軸（推進、停止、伸縮など）を加え、記録を直す。全作品に効くが、521記録の読み直しが要る。
   - (c) 揺れの大きい分類（move、manipulate、accelerate、transform）について、タグの付いた作品を基準に記録を見直す。範囲は小さいが、新しい軸がない限り揺れは再発する。
3. **field_1D**。6作品の`gameplay_dimensions`を原資料で確かめ、記録方針で遊びの次元を誰の動きで決めるかを明確にするかを、KB保守の候補（BACKLOG）にするか。
4. **タグをKBに取り込むか**。タグの中身（タグ110種類と作品の対応、説明文）を、出典として `sources/` に固定した写しで記録するか。今は点検のたびにリポジトリを取得する。

### 著者の判断（2026-11-06）

著者は「1. 案に沿う 2. b 3. する 4. 記録する」とした。

1. **範囲**：操作の型・規則・ふるまいの23タグを、Atlasが表すべき見落としとする。題材の3タグ（宇宙、天候、水）は範囲外とする。空間・形の11タグは、案で扱いを決めていなかったため保留のままである。
2. **表し方**：(b)。記録の語彙に操作の目的の軸を加え、記録を直す。設計案を下に示す。記録・語彙はまだ変えていない。
3. **field_1D**：BACKLOGの「Verification and coverage」に、6作品の`gameplay_dimensions`の確認と、記録方針の明確化を加えた。
4. **タグの記録**：タグの元データの固定した写しを [sources/mechanic-tags-2023.md](../../sources/mechanic-tags-2023.md) と [sources/mechanic-tags-2023.json](../../sources/mechanic-tags-2023.json) に記録した。生成は [scripts/collect-mechanic-tags.py](../../../scripts/collect-mechanic-tags.py)。点検のスクリプトは、リポジトリの取得ではなくこの写しを読むようにした。結果は写しの導入の前後で変わらない（判定の境界の揺れは、上記のとおり乱数の扱いを直して取り除いた）。

### (b) の設計案（著者の確認待ち）

**事実**（前提）
- 記録の操作の`category`（[記録方針](../../games/mechanics-data-plan.md)の「3. actions」）は、動きの種類を表す15語（move、aim、attack、…）である。
- 著者のタグのうち操作の型（`on holding:` など6分類・37タグ）は、動詞にすると31種類ある：adjust angle、attack、avoid、change field、charge、defend、defenseless、detach、erase、extend、fall、flap、go forward、inhale、jump、jump into another、locate、move、pierce、power up、reverse state、rotate、select、select route、shoot、spawn、split、stop、throw、thrust、turn。
- `on got item:`（アイテムを取ったとき）の3タグは入力ではなく、取得の相互作用で起きる。

**案**
1. **操作の目的 `purpose`** を、actionsの各行（取得で起きる効果は、interactionsの効果）に加える。値の語彙は、著者の31の動詞をそのまま使う。複数に当たる場合は配列にする。既存の`category`は動きの種類として残す。
   - Atlasのtokenは`purpose=<値>`と、入力との組`signal>purpose=<信号>><値>`を加える。
   - 31語に当てはまらない操作は、これまでの語彙の追加と同じく、著者の判断で値を足す。
2. **規則・ふるまいの13タグ**は操作ではないため、1では表せない。受け皿として、ゲーム単位の欄（例：`game.data.mechanic_tags`）に、著者のタグのうち自機・武器・障害物・規則の分類（54タグ）を語彙として記録する案がある。これは(b)の範囲を超えるので、別に判断が要る。
3. **進め方**：
   - 先に試行として、on_holding_extendの10作品と、伸縮の調査で見つけた作品（BOX SNAKE、CLEANER、TR BEAM、TROJAN DEFENSE、COUNTER B、TONGUE HUNTER）の約16記録に`purpose`を付け、この点検を再実行して効果を測る。
   - 効果があれば、全521記録へ広げる。
   - タグの付いた159作品では、著者の操作タグそれぞれに対応する`purpose`がその作品の記録にあるかを、検査スクリプトで照合する。
   - 著者のタグと記録が食い違う作品は、一覧にして著者に確認する。

**判断事項**
1. `purpose`の語彙を、著者の31の動詞にするか。
2. 規則・ふるまいの13タグのために、ゲーム単位の欄を設けるか（(b)の範囲外）。
3. 試行の約16記録から始めるか。

### 試行（2026-11-06）

著者の判断：「1. する 2. 作る 3. 試行から」。

#### 実施したこと
- 語彙0.6として、操作の目的`purpose`（著者の動詞31語）と、ゲーム単位の`mechanic_tags`（自機・武器・障害物・規則の54タグ、basisは`author_index_2023`か`survey`）を加えた。対象は[語彙表](../../games/mechanics/vocabulary.json)・[schema](../../games/mechanics/schema.json)・検査器と、[記録方針](../../games/mechanics-data-plan.md)の「1. game」「3. actions」。
- 16記録（on_holding_extendの10作品と、BOX SNAKE、CLEANER、TR BEAM、TROJAN DEFENSE、COUNTER B、TONGUE HUNTER）の操作35件に`purpose`を付けた。12記録には著者のタグを写し、著者のタグのない4記録には調査者の判断で1つずつ付けた。値と理由は各記録のclaim（`c-purpose-20261106-*`、`c-mechanic-tag*-20261106*`）にある。
- 記録を作るなかで分かったこと：
  - 著者は、伸びるビームのTR BEAMを`inhale`（吸い込む）、COUNTER Bを`shoot`としている。どちらも、私が伸縮としてまとめていた作品である。
  - SCAFFOLDとTWIN Pでは、著者のタグは「押した瞬間」の操作なのに、記録では入力がreleaseに対応している。どちらが正しいかは確かめていない（reasoningに記録）。
  - 縮む処理が自動の移動と同じ操作にまとめられている記録（TAPPUMP、TR BEAM）があった。記録方針で、その場合は付けないと定めた。
- Atlasの生成器は変えていない。全記録に値が付くまで、試行の記録だけが新しいtokenを持つためである。Atlasを作り直して、tokenと距離・配置・群が変わらないことを確かめた（根拠の引用だけが変わった）。

#### 効果の試算
生成器の距離関数で、新しいtokenを加えた場合を計算した。試行の16記録だけが新しいtokenを持つので、全作品との比較では試行の記録が一律に遠ざかる。そのため、16記録の中だけで比べた。

| 表し方 | TAPE J–BOX SNAKE（16記録中の順位） | 伸縮どうしの平均距離 | 伸縮とTR BEAM・COUNTER Bの平均距離 |
| --- | --- | --- | --- |
| 現在 | 0.900（9位） | 0.822 | 0.786 |
| InputとActionsに`purpose`のtokenを足す | 0.865（8位） | 0.812 | 0.797 |
| `purpose`を独立のカテゴリにする（重み1） | 0.820（4位） | 0.808 | 0.808 |
| 同（重み1.5、タグも1.5） | 0.791（4位） | 0.803 | 0.816 |
| 同（`purpose`の重み3、タグ1.5） | 0.696（3位） | 0.774 | 0.820 |

ここでの「伸縮」は、`purpose`にextendを持つ14記録である。

**解釈**
- `purpose`をInputとActionsに混ぜると、効果はほとんどない。数十のtokenに1〜2個加わるだけで、カテゴリ内の重なりの割合（Jaccard）がほとんど変わらない。
- 独立のカテゴリにすると効く。重み1.5以上で、伸縮の作品どうしが、伸縮でない作品より近くなる。
- それでもTAPE J–BOX SNAKEの距離は0.7前後に残る。相互作用・空間・得点は実際に違うので、これは正しい差と考えられる。

#### 判断事項
1. **Atlasでの表し方**。`purpose`と`mechanic_tags`を、それぞれ独立のカテゴリにするか。重みをいくつにするか（試算では1.5以上で効く）。
2. **全記録への展開**。残る505記録に`purpose`を付ける。
   - タグのある149記録（159作品。複数variantの作品を含む）では、著者のタグを写し、操作に対応させる。
   - タグのない356記録では、調査者が原資料から判断する。
   - 1記録あたり、操作の一覧と原資料の該当箇所を読み直す作業になる。
3. **`mechanic_tags`の調査者の判断**。タグのない記録に、調査者がゲーム単位のタグを付けるか。付ける場合、Atlasでは著者のタグと同じ重さに扱うか。調査者の判断は、操作の目的より解釈の幅が大きい。

### 全記録への展開（2026-11-06）

著者の判断：「1. 独立。重みは試算に沿って適切に 2. 全てに展開 3. 判断で付けよ。重みは適切に調整」。

#### 記録
**事実**
- 521記録すべてを語彙0.6にした。操作858件に`purpose`を付けた（著者のタグに基づく明示182件、調査者の判断による推定676件）。手動の操作902件のうち、31語に当たらない69件（メニュー、やり直し、倍率を戻す、など）には付けず、notesに理由を書いた。
- 著者の「アイテムを取ったとき」のタグ（power up、spawn、reverse state）は、12記録・13件の取得の相互作用に付けた。
- ゲーム単位の`mechanic_tags`：著者のタグを128記録に212件写した。著者のタグのない作品には、調査者の判断で117記録に141件付けた。付けたのは、記録の実体・関係・相互作用から明らかに言えるものだけである（紐でつながる、尾や仲間が連なる、かすり点、連鎖、時間の巻き戻し、など）。
- 判断の材料は各記録の操作と相互作用の記述（第二読で原資料から書いたもの）で、原資料は読み直していない。根拠のclaimは、その操作が既に引いている原資料の位置を引く（前例：2026-11-05のdurationの整理）。
- 著者のタグとの照合で、題名だけが同じ別作品（2026年のPILEUP、Flash版ORBIT MAN）に著者のタグが付く誤りがあった。プレイURLの一致を題名の一致より優先して直した。
- 4検査は全てexit 0。

#### 著者のタグと記録が食い違うもの（判断事項）
**事実**：次の12件は、著者のタグと記録の内容が合わない。記録の読みを優先して値を付け、どちらが正しいかは確かめていない。

| 作品 | 著者のタグ | 記録 |
| --- | --- | --- |
| SCAFFOLD | on pressed: turn | 入力はrelease |
| TWIN P | on pressed: reverse state | 入力はrelease |
| JUMP ON | on pressed: select route | 入力はhold |
| NOT TURN | on pressed: select route | 入力はhold |
| BOTTOP | on pressed: jump | 入力はhold |
| SUB JUMP | on pressed: jump | 入力はhold |
| PARKING | on holding: thrust | ホールドは車の向きを変える（rotateとした） |
| UNCTRL | on holding: rotate | ホールドは弾を上へ加速する（thrustとした） |
| ROLL S | on holding: avoid | ホールドは射撃とスクロールの停止で、避ける操作に当たるものがない |
| SHINY | on holding: move | ホールドは雨を降らせる操作で、移動に当たるものがない |
| TILTED | on pressed: turn | 押す操作はジャンプだけ |
| T LANES | on got item: spawn | 取得の相互作用がない |

**解釈**：信号の食い違い（6件）は、記録が押下・解放の細かい区別を、著者のタグがボタン操作の大まかな区別をしているためと考えられる（未確認）。残りの6件は、記録の漏れか、著者のタグの付け方の違いである可能性がある。

#### Atlas
**事実**（生成器0.9.0、feature `tokens-1.0`）
- カテゴリを2つ加えた。Purpose（`purpose=…`、`signal>purpose=…`、取得の`item>purpose=…`）と、Mechanic tags（`tag=…`）である。
- Mechanic tagsは、調査者の判断（推定のclaim）もtokenにする。他のカテゴリでは、これまでどおり明示のclaimが要る。tokenの根拠には推定であることが残る。
- Mechanic tagsは、両方の作品がタグを持つ場合だけ比べる。タグがないことは仕組みがないことを意味しないためである。
- **重みの選び方**：重みを変えた試算で次を比べ、Purpose 1.5、Mechanic tags 0.5とした。

| Purpose / Mechanic tags | 似ている作品3本が変わる作品 | 伸縮の25作品で、近傍に伸縮の作品がある数 | TAPE J→BOX SNAKE |
| --- | --- | --- | --- |
| 0 / 0（従来） | — | 7 | 0.900（195位） |
| 1 / 0.5 | 355 | 15 | 0.811（27位） |
| 1.5 / 0.5 | 410 | 18 | 0.770（17位） |
| 1.5 / 1 | 422 | 17 | 0.781（19位） |
| 2 / 1 | 441 | 18 | 0.746（11位） |

  - Purposeは、試行でも全体でも1.5で効き、2にしても改善はわずかだった。
  - Mechanic tagsは、上げても伸縮の作品のまとまりは改善しなかった。約4割が調査者の判断なので、低くした。
- 作り直した後の値：
  - 似ている作品3本が変わったのは521中402（重なりの平均0.61）。
  - 「近い作品なし」は51→56。`CLOSE_LIMIT` 0.7は変えていない。
  - 射影の近傍一致（seed 42）はk=3で0.429→0.443、trustworthinessは0.845→0.863。
  - 群：細かい段38（確かな群31→23）、中間55（25→31）、粗い段56→54（25→26）。
- 近傍の例：BOX SNAKE（著者のタグなし）の3本はCIRCLE W・CLEANER・SQUARE BARで、伸縮の調査で見つけた作品になった。TAPE JはMAGNETIC PENDULUM・GRAVELER・BALL TOURである。
- 著者のタグとの照合：表せていないタグは37→10。残る10は全てfieldのタグで、`mechanic_tags`に含めていない分類である。

**解釈**
- 照合の改善は循環している。タグの付いた作品では、`purpose`も`mechanic_tags`も著者のタグから作った。そのため37→10は、著者のタグが記録に入ったことの確認であり、Atlasが仕組みを読めるようになったことの独立した証拠ではない。
- 独立した手がかりは、著者のタグのない作品の近傍である（BOX SNAKEなど）。ただし、その値は調査者の判断による。
- 近傍は大きく変わった。直前のtokens-0.9（ありふれたtokenの整理、521中477）に近い規模で、新しい2つのカテゴリが多くの作品の最も近い作品を入れ替えた。

**検査**：`tests/atlas-build.py`に、Purposeのtoken、推定を受け入れるMechanic tags、両方がタグを持つ場合だけ比べる規則の固定例を加えた。ブラウザ試験9本は全てexit 0（外部画像の取得は遮断されたので、`tests/*.png`は元に戻した）。

#### 判断事項
1. 上の12件の食い違いを、どう扱うか。著者に確認して記録または語彙を直すか、現行のままとするか。
2. fieldの19タグ（題材3と空間・形11を含む）を`mechanic_tags`に加えるか。
3. 似ている作品の大きな入れ替わりを受け入れるか。ビューアで実際の近傍を見て判断してほしい。

### 食い違いと場のタグの判断（2026-11-06）

著者の判断：「1. 記録の読み 2. 空間を加えるが題材は入れない 3. 受け入れる」。

#### 記録
**事実**
- **12件の食い違い**：記録の読みに従う現行の値のままとした。[データ方針](../../games/mechanics-data-plan.md)に、著者のタグが記録の読みと食い違うときは記録の読みに従い、ゲーム単位の著者のタグは消さずに写す、と書いた。
- **場のタグ**：語彙0.6の`mechanic_tags`に、fieldの空間・形の16タグを加えた（計70タグ）。題材の3タグ（space、water、weather）は入れない。0.6は未commitなので、版を上げずに同じ版へ値を足した。
  - 著者のタグ：81記録に101件写した。題材のタグ14件は写していない。
  - 調査者の判断：著者のタグのない作品の163記録に199件付けた。多い順にoutpost 54、bottomless 40、spike 25、3D 21、floors 16、lanes 8、1D 6、rotate 5、holes 5、roughness・pins・gravity・connected 各4、press 3。regenerateとmultipleは付けていない。
  - 判断の材料は、記録の空間（`space`）・終了条件・実体の記述で、原資料は読み直していない。根拠のclaimはinferredで、理由をreasoningに書いた。
- **読み方の線引き**（調査者の判断）：
  - outpostは、著者の説明「自機がやられる以外の終了条件」と読んだ。敵や物が場所に届く、守る物を失う、判定を誤る、などである。時間切れだけのものは含めなかった。
  - bottomlessは、操作する物（自機、運ぶ物）が画面の下へ落ちると失敗するもの。上下どちらへ出ても失敗する飛行型も含めた。
  - spikeは、地形・壁・棘として描かれる物に触れると失敗するもの。外周の壁だけのものは含めなかった。
  - 3Dは、奥行きのある視界で遊ぶもの。3Dで描画するが操作面が2Dの作品（rRootage、PARSEC47、Gunroarなど）は含めなかった。
  - gravityは、引力の源（惑星、ブラックホール、磁極）があるもので、普通の落下は含めなかった。
- **検査器**：自己検査の基準の記録（PAKU PAKU）が0.6になり、古い語彙で新しい値を拒む検査が働かなくなっていた。基準を0.1の形に戻してから検査するよう直した。4検査は全てexit 0。

#### Atlas
**事実**（tokens-1.0のまま、Mechanic tagsの重み0.5）
- 重みを0〜1で試算した。伸縮の25作品で、近傍に伸縮の作品がある数は、0では19、0.5では18、1では17だった。上げるほど近傍の入れ替わりが増えるので（試算の数え方で、場のタグを加える前と比べ0.5は131、1は207）、0.5のままとした。
- 場のタグを加える前と比べ、似ている作品3本が変わったのは521中113（重なりの平均0.92）。tokens-1.0より前と比べると406（0.60）。
- 「近い作品なし」は56→62。`CLOSE_LIMIT` 0.7は変えていない。
- 射影の近傍一致（seed 42、k=3）は0.443→0.434、trustworthinessは0.863→0.877。
- 群：細かい段35（確かな群27）、中間54（29）、粗い段52（24）。
- 近傍の例：BOX SNAKEはCIRCLE W・CLEANER・SQUARE BARのまま。TAPE JはMAGNETIC PENDULUM・BALL TOUR・GRAVELERになった。
- 著者のタグとの照合：表せていないタグは10→3。残る3つは題材のタグ（weather、water、space）で、範囲外とした分類である。

**解釈**
- 10→3も、前回と同じく循環している。タグの付いた作品では、場のタグを著者のタグから写したためである。
- 調査者の判断のうち、outpostとbottomlessが多い。outpostは著者の説明の幅が広く、読み方で数が大きく変わる（著者の作品では159中20、13%。調査者の判断では362中54、15%）。

**検査**：`tests/atlas-build.py`に、TILTEDの場のタグが明示のtokenになること、題材のタグがtokenにならないことの固定例を加えた。ブラウザ試験10本は全てexit 0（`tests/*.png`は元に戻した）。

#### 残ること
- 調査者の判断（推定）のpurpose 676件とタグ340件は、記録の記述から付けたもので、原資料では確かめていない（[BACKLOG](../../../BACKLOG.md)）。

### 意味の重なるtokenの整理（tokens-1.1、2026-11-06）

著者の問い「今回のtoken追加により、ほぼ同じ意味になっているtokenなどが無いか確認せよ」と、その後の判断「1. 推奨で除く 2. そのまま」による。

#### 確認
**事実**（tokens-1.0、3作品以上が持つtoken）
- 今回の2カテゴリのtokenと、持つ作品の集合のJaccardが0.75以上の組は33組あった。全てPurposeのtokenで、Mechanic tagsには無かった（最大はfield:1Dと空間の1次元の0.53、outpostと目的の失敗による終了の0.54、weapon:chaseと弾が敵を狙う関係の0.57）。
- 重なりは3種類あった。
  1. **他のカテゴリの言い直し**：操作に付けた目的891件のうち454件は、操作の分類を言い直しただけだった（移動→move 192件、攻撃→shoot・attack 110件、加速→thrust 48件、照準→adjust angle 25件、配置→locate 24件、回転→rotate 24件など）。目的が全てこの言い直しの記録は、目的を持つ510記録中206ある。このため、Inputの「入力→操作」とPurposeの「入力→目的」が、同じ作品にほぼ揃って付いていた（例：相対移動→移動、12作品で一致）。
  2. **Purposeの中**：一つの入力にだけ結び付く目的では、「目的」と「入力→目的」がほぼ同じ作品に付く（ホールド→溜める、押下→羽ばたく、など）。Inputの「入力」と「入力→操作」と同じ作りである。
  3. **取得の効果**：「アイテムで…」は「目的…」と同じ作品に付く（パワーアップ6作品、増える3作品）。今の記録では、その目的が取得からしか生じないためである。
- 試算では、どれを除いても、伸縮の作品のまとまり（25作品中18）とTAPE J→BOX SNAKEの距離（0.770）は変わらなかった。

#### 著者の判断と反映
- 1を除き、2と3はそのままとする。
- 生成器0.9.1、feature `tokens-1.1`：操作の分類を言い直すだけの目的には、「入力→目的」（`signal>purpose=…`）を出さない。対応は`CATEGORY_RESTATED_BY_PURPOSE`（move→move、aim→adjust angle、place→locate、rotate→rotate、attack→shoot・attack、select→select、detach→detach、defend→defend、evade→avoid、accelerate→thrust）。`purpose=…`は残す。分類と違う目的（例：移動の操作でjump）の「入力→目的」も残す。記録は変えていない。
- Purposeのtokenは全体で1,776から1,285になった。

**事実**（作り直した後）
- 重みを試算した。Purpose 1.5では伸縮の作品の近傍が18、2では21、2.5では23だった。近傍の入れ替わり（整理の前と比べて）は1.5で197、2で288である。この指標は重みを上げるほど良くなり、何を良いとするかが循環している。そのため、1.5のままとした。
- 整理の前と比べて、似ている作品3本が変わったのは521中183（重なりの平均0.86）。「近い作品なし」は62→58。
- 射影の近傍一致（seed 42、k=3）は0.434→0.427、trustworthinessは0.877→0.873。群：細かい段37（確かな群26）、中間55（35）、粗い段54（29）。
- BOX SNAKE・TAPE J・rRootageの3本は変わらなかった。
- 著者のタグとの照合：表せていないタグは3→4。増えたのは「指した位置で置く」（on tapped location: locate、3作品）である。MAKE MAZEとVH WALLSは操作の分類がplaceで、「入力→目的」が出なくなった（Inputの「指した位置→置く」は残る）。一方、T HANOIは分類がmanipulateなので「入力→目的」が残る。3作品をまとめて結ぶtokenは「目的：locate」だけになった。

**解釈**：MAKE MAZEとVH WALLSの「指した位置で置く」は、Inputの側に表されていて、失われていない。弱く見えるのは、分類の違う作品（T HANOI）とのつながりである。言い直しを除いた結果として、受け入れられる範囲と考える。

**検査**：`tests/atlas-build.py`に、rRootageで言い直しの「入力→目的」（hold→shoot、方向→move）が出ず、分類と違う目的（hold→erase）が残る固定例を加えた。4検査、Atlasの試験、ブラウザ試験10本は全てexit 0（`tests/*.png`は元に戻した）。

### 2つのMETEORITE（2026-11-06）

著者の問い「2つあるMETEORITEは類似していない？」と、その後の判断「1. つける 2. 揃える 3. typingcommandなども含めてキーボード全体を使うというtokenの追加を検討」による。

**事実**
- Zaurus版（`meteorite`）とPC-6001版（`meteorite-pc6001`）は、キーの配置が画面の区画に対応し、押したキーの区画の隕石を打ち落とし、地上に届いた隕石の損害で終わる。tokens-1.1での距離は0.837で、互いの33〜35位だった。
- 離れていた理由：
  - キーの位置が画面の位置に対応することは、入力装置の`original_name`と`boundary_scope`の文にしか無く、信号はどちらも`press`だった。
  - 調査者の判断の不揃い：Zaurus版に`field:outpost`が無く（隕石が地面に届くと残機が減る相互作用`impact`を見落とした）、目的はZaurus版がshoot、PC-6001版がattackだった。
  - 実際の違い：3Dか文字の格子か、得点の有無と15面の成功、照準からlaserか区画に直接の爆風か、町の損害が残って時間で直るか。
- 著者の判断で、Zaurus版に`field:outpost`（basis=survey）を加え、PC-6001版の目的をshootに揃えた。作り直した後の距離は0.757で、Zaurus版から9位、PC-6001版から12位。試算（0.692、2位）より遠いのは、PC-6001版の操作の分類がattackなので、tokens-1.1で「入力→目的」（press→shoot）が言い直しとして出ないためである。似ている作品3本が変わったのは521中3。
- 現在の近傍：Zaurus版はLaser Command・typingcommand・BOUNCY BALLS、PC-6001版はtypingcommand・CIRCLE TRIANGLE CROSS・Sensya。

#### キーボード全体を使う入力（検討）
**事実**：入力装置にkeyboardを持つ記録は114ある。大半は方向キー（矢印・WASD）と数個のボタンである。キーを選ぶこと自体が操作の内容になっている記録は次の6作品で、全て信号は`press`である。
| 作品 | キーの使い方 |
| --- | --- |
| METEORITE（Zaurus） | 各キーが画面上の照準の位置に対応（上3段×10列と下1段×7列） |
| METEORITE（PC-6001） | 24個のキーが6列×4段の区画に対応 |
| typingcommand | 敵のミサイルに付いた文字のキーを押して迎撃する |
| DIGI10 | 数字キー1〜9で数を入れる |
| CONSOMATON | 文字を打って規則を編集する |
| Inf-regex-q | 入力欄に正規表現を打つ |

著者の判断：「1. B 2. 0.6へ 3. 6作品」。

**事実**
- 語彙0.6の信号に、任意の`key_range`（値`whole_keyboard`）を加えた（[データ方針](../../games/mechanics-data-plan.md)）。categoryは`press`のまま残す。位置か文字かは信号のnotesに書いた。根拠のclaimはexplicitで、その信号が既に引いている原資料の位置を引く。
- 上の6作品の信号に付けた。
- 生成器0.9.2、feature `tokens-1.2`：Inputに`key_range=whole_keyboard`を加えた。ビューアは「Uses the whole keyboard (the key chosen matters)」と表示する。
- 作り直した後、似ている作品3本が変わったのは521中5（sort-war、soniper、MAZTIC、BLINK SCOPE、MOLE N。どれも6作品のいずれかが近傍から外れた）。METEORITEどうしの距離は0.757→0.752。
- `tests/atlas-build.py`に、このtokenが6作品だけに付く固定例を加えた。4検査、Atlasの試験、ブラウザ試験10本は全てexit 0。

### 操作の目的の付け誤りの点検（2026-11-06）

著者の問い「shoot、attackに類する付与誤りが考えられるものが他にあるか？」と、その後の判断「R WHEELはjump + shootで正しい。BallBlastはB BLASTにならう。他は推奨で。他の系統も点検する」による。

#### shoot・attackの系統
**方法**：目的がshoot・attack・erase・throw・pierceの操作（約150件）で、記録の効果（弾の役projectileを持つ物を生むか、その場で壊すか）を著者のタグの定義と比べた。定義：shootは「弾を撃つ」、attackは「武器を伸ばすなどして、範囲に入った敵を攻撃する」、eraseは「範囲の中のものを消す」。著者自身が付けた例として、照準の位置に爆発を起こすSIGHT ONはshoot、自分の周りに爆発を起こすBOMB UPはattack、ホールドで範囲を広げて離すと消すB BLASTはeraseである。

**事実**（直したもの。全て調査者の判断のinferredで、claimのreasoningに理由を書いた）
| 作品（操作） | 前 | 後 | 根拠 |
| --- | --- | --- | --- |
| Gunroar（槍を撃つ） | attack | shoot | 弾（projectile）を撃ち出す |
| THRUST STRAFE（炎） | attack | shoot | 炎の弾を5個撃ち出す |
| ZIG SABER（剣と衝撃波） | attack | attack・shoot | 剣で斬り、衝撃波の弾も撃つ |
| STAR EATER（離して爆発） | attack | erase | 溜めた量で決まる範囲を離すと消す（B BLASTと同じ形） |
| GRAVITY WELL（波動） | shoot | change_field | 原資料で確認：「[Tap] Anti Gravity Pulse」。波がブラックホールを押しのけ、惑星も反対へ押す。何も壊さない |
| PULSE PIPER（ホールド） | charge | charge・extend | 原資料で確認：溜まる量だけ上下の隙間が広がり、障害物をくぐれる |
| PULSE PIPER（離す） | shoot | 付けない | 原資料で確認：溜めた量が次の点の得点になり、隙間が戻るだけ。31語に当たらない（notesに書いた） |

- 変えなかったもの：R WHEEL（jump・shoot、著者の判断で正しい）、BallBlast（erase、著者の判断でB BLASTにならう）、PC-6001版METEORITE（shoot、SIGHT ONと同じ形）。弾の役を付けていないshotを生むもの（B WALLSなど）、弾を飛ばさず当たり判定する射撃（RICOCHET PINS）、溜め撃ちの解放（Torus Trooper、PARSEC47）、著者のタグによる明示の値（COUNTER B、D MISSILE、SIGHT ON、LINE Bなど）、撃った弾をその場で爆発させるDIMCOM（attack）も妥当と見た。
- Atlasを作り直し、似ている作品3本が変わったのは521中17。4検査、Atlasの試験、ブラウザ試験10本は全てexit 0。

#### 他の系統（点検、判断事項）
**方法**：著者の定義で分かれる語の組を、記録の「連続か一度か」（continuous）と効果（速度を変えるか位置を変えるか、何の向きを反転するか）と照らした。著者が明示で付けた例を線引きの手がかりにした。

**事実**
- **turnとreverse_state**：著者の明示の例では、自機の進む向きを反転する操作はturn（THUNDER、TWHOLS、SMILY ANGRY、EMBATTLED、D LASER）、物や属性の向きを反転する操作はreverse_state（TEETERの傾きの符号、WIPER、T LANES）である。調査者の判断では、回り続ける物の回る向きを反転する操作を、CLOCK TURRET・ROLL HOLD・TROJAN DEFENSE・JUGGLING CHAINではreverse_stateとしたが、INVINCIBLE MAN（turn-direction）・ORBIT GRAZER（orbit-direction）・PERISCOPE PING（turn-direction）ではturnとしていた。
- **rotateとturn**：著者の定義でrotateは「ホールドして回す」、turnは「押して90°・180°向きを変える」。押すたびに一段だけ回す操作を、ENVIRON（ピースを90°）とMETEO PLANET（惑星を90°）ではrotateとしていた。PHOTON LINEは同じ形だが、著者のタグがon holding: rotateなので明示の値として残す。
- **thrustとmove**：著者の定義でthrustは「慣性をもって前や上へ加速する」、moveは「押している間動き、速さが増す」。速度ではなく位置を直接動かすHOPPIN HAZARDS（大きくなって上がる／縮んで下がる）とNEON POLLINATOR（光って上がる／暗くなって下がる）をthrustとしていた。
- ホールドで速くなる操作（分類accelerate）をmoveとしたもの19件は、著者がBALLS BOMBS・BS FISH・NOT TURN・CLEAN ROBOに付けたon holding: moveと同じ形で、妥当と見た。
- jumpとflap：地面の条件の無いjumpが40件あるが、著者の定義は「何度も跳べる」を含み、空中で上へ加速し続けるflapに当たるものは無かった。
- select・locate・detach・stop・defend・avoidなどは、分類との対応に矛盾は見つからなかった。

著者の判断：「候補で直せ」。

**事実**：次のように直した（全て調査者の判断のinferredのまま、claimのreasoningに理由を書いた）。
| 作品（操作） | 前 | 後 |
| --- | --- | --- |
| INVINCIBLE MAN（turn） | turn | reverse_state |
| ORBIT GRAZER（reverse） | turn | reverse_state |
| PERISCOPE PING（fire-turn） | shoot・turn | shoot・reverse_state |
| ENVIRON（rotate） | rotate | turn |
| METEO PLANET（advance-quarter） | rotate | turn |
| HOPPIN HAZARDS（grow-rise、自動のshrink-fall） | thrust | move |
| NEON POLLINATOR（glow-rise、自動のdim-fall） | thrust | move |

Atlasを作り直し、似ている作品3本が変わったのは521中27。4検査、Atlasの試験、ブラウザ試験10本は全てexit 0。

### SINE CIRCUSとSIN CAR、操作の分類transformとmanipulate

著者の問い（2026-11-06）：「SIN CIRCUS と SIN CAR が 余り近くないのは、スクロール方向の違いなどが効いている？」

**事実**：距離は0.880で、SINE CIRCUSから見てSIN CARは36位、逆は95位だった。スクロールの違い（Space/Time）の寄与は0.10で、揃えても0.78にしか下がらない。大きいのはInteractions・Role transitions・Purpose（各0.15）だった。両作品の核（自機は正弦の道筋を自動で進み、プレイヤーは道筋の形だけを変える）を表すtokenがなかった。操作の分類がtransform（SINE CIRCUS）とmanipulate（SIN CAR）に分かれ、SIN CARの操作には目的がなかった。

**事実**：transformとmanipulateには定義が書かれておらず、manipulate 155件・transform 25件のうち、同じ伸縮や反転が両方に散っていた（伸ばす操作はBOX SNAKE・TWIN P・CLEANERがmanipulate、SLIME STRETCHER・T PUNCH・PIN CLIMBがtransform）。

著者の判断：「まず現状をコミット。その後 1. で考える」（1.はSIN CARに目的extendを付ける案）、境目を決めて振り分け直す案Bについて「Bで進めよ」、判断の要るTAPE Jについて「tape j は transform」。

**事実**：境目を次のように定め、データ計画に書いた。transformは自機や物体の体（付いた腕・舌・紐・線を含む）の大きさ・長さ・形・色・相を変える操作。manipulateはそれ以外の状態（道筋・重力・場のマス・速さ・時間・視点・倍率・進行）を変える操作で、効果の届く範囲（選択範囲・妨害範囲・探知の輪・ビームの射程・反撃の弧）もここに入る。形の変化が溜め・減速・押し込みの副産物にすぎない操作は、purposeが示す主な働きに従ってmanipulateのまま（STAR EATER・PULSE PIPER・MONKEY T・TORNADO TWISTER・NEON POLLINATOR・RICOCHET PINS）。

| 前 | 後 | 操作 |
| --- | --- | --- |
| transform | manipulate | SINE CIRCUS（stretch-curve：道筋の間隔）、REV GRAV（重力の反転）、EXVERT（場のdotの反転） |
| transform | attack | DIMCOM（detonate：弾を消して爆発を出す） |
| manipulate | transform | BOX SNAKE（stretch、auto-retract）、CIRCLE W（expand、auto-shrink）、PHASERUN（grow、resize）、CLEANER（extend）、SQUARE BAR（grow）、TWIN P（stretch）、TAPPUMP（pump）、TONGUE HUNTER（retract）、GRAVITY BOMB・IN AND OUT（pulse-body）、SPRINGING（restore-body-height）、NS CLIMB（reverse：極の切り替えを色と同じ相と読む）、VINE CLIMBER（deform-vine） |
| move | transform | TAPE J（pull、retract） |

SIN CARのset-frequencyには目的extendを付けた。全て調査者の判断のinferredで、claimのreasoningに理由を書いた。

**事実**：Atlasを作り直し（生成器とfeatureの版は変えない）、似ている作品3本が変わったのは521中40。SINE CIRCUSとSIN CARは0.762で、互いの3位と5位になった。TAPE JとBOX SNAKEは0.637で、互いの2位と5位になった（この点検の発端の組）。kNN一致（k=3）は0.4197、trustworthinessは0.874。4検査、Atlasの試験、ブラウザ試験10本は全てexit 0。

### BallBlastとB BLAST

著者の問い（2026-11-06）：「ball blast と b blast は 遠い？」

**事実**：距離は0.778で、BallBlastから見てB BLASTは3位、逆は11位だった。目的erase、絶対位置と押す入力、武器で障害を壊すこと、消した数の点、目標の失敗での終了が共通する。大きな差は、B BLASTの「押して中心を置く→ホールドで広げる→離して消す」（Purpose・Input・Actions）と、B BLASTの記録に多い球の振る舞い（Interactions）で、ルールの違いとして妥当と見た。

**事実**：著者のタグ`obstacle:well up`の代表作はB BLASTだが、白い球が下から湧いて積み上がるBallBlastには付いていなかった。調査者の判断のタグは`field:outpost`だけだった。逆にB BLASTには`field:outpost`がない（球が天井に届くと終了）が、著者がタグを付けた作品は著者のタグを写す決まりなので加えない。

著者の判断：「ballblast に2つを付ける。 ballblast の輪は接触しても何も起きないので自機ではない」

**事実**：BallBlastに`obstacle:well up`と`rule:physics`を付けた（basis=survey、inferred）。輪blast-ringの役割を`player`・`weapon`から`weapon`だけにした（著者の言明をclaimのreasoningに引き、explicit）。輪を動かす操作の分類`aim`・目的`move`はそのまま。Atlasを作り直し、似ている作品3本が変わったのはBallBlastだけで、B BLAST（0.752）が1位になった。B BLASTから見たBallBlastは5位。4検査、Atlasの試験、ブラウザ試験10本は全てexit 0。

### BOXINBOXとNoiz

著者の問い（2026-11-06）：「boxinbox が noiz の近くにあるのはなぜ？」

**事実**：距離は0.509で、BOXINBOXから見てNoiz（Java版・Palm版）が1位。Input（マウス位置で自機を動かす）、Resource conversion（levelを持つ）、Purpose（目的move）の3カテゴリが、どれも少ないtokenの完全一致で距離0になり、重み9.5のうち3.5を占めた。Interactions・Space/Time・Scoringは共通なし、Progressionは「levelがある」だけが共通。Role transitionsとMechanic tagsは両方とも空で比べていない。両作品の中身（入れ子の箱と回る重力、弾幕）は全て違う側に入っている。

**事実**：生成器の試算。tokenの少ないカテゴリの重みを下げる（和集合が3未満/5未満なら比例して下げる）と、このペアは0.649/0.709で、BOXINBOXから見たNoizは4位。似ている作品3本が変わるのは521中414/471。よくあるtokenを軽く数える（IDF重みのJaccard）と0.503・2位で、変わるのは394。どれも全体を大きく入れ替える一方、このペアは近いまま残る。BOXINBOXにはもっと似た作品がなく（3位以下は0.56前後）、孤立した作品の1位に入っている状態と見て、生成器は変えないことを勧めた。

**事実**：BOXINBOXの特徴を表すtokenがなかった。著者のタグでは`player:multiple`・`field:gravity`・`field:multiple`が当たると読んだ。Mechanic tagsは両方にタグがある時だけ比べるので、付けてもNoizとの距離は変わらない（試算済み）。

著者の判断：「タグを付与」

**事実**：3つを付けた（basis=survey、inferred）。Atlasを作り直し、似ている作品3本が変わったのはBOXINBOXだけ（3位がWALLALLからSKI GAMEへ）。4検査、Atlasの試験、ブラウザ試験10本は全てexit 0。

### FROM FOUR SIDESとFROM TWO SIDES

著者の問い（2026-11-06）：「from for sides と from two sides は 操作が違うので遠い？」

**事実**：距離は0.640で、FROM FOUR SIDESから見て21位、逆は24位だった。入力の違い（方向キーとマウス位置）の寄与は0.125で、主因ではなかった。大きかったのはInteractions（0.17）で、同じ仕組みが違う書き方で記録されていた。両作品の核（列で押し寄せる矢の隙間を抜ける）を表すのは著者のタグ`rule:pass through gap`だけで、FROM FOUR SIDESには付いていなかった（著者のタグのない作品）。

著者の判断：「1, 2 両方実施」（1はタグの付与、2は記録の不揃いを原資料で読み直して揃える）。

**事実**：両作品の保存原資料（FROM FOUR SIDESのMain.hx、FROM TWO SIDESのmain.js）を読み直し、FROM TWO SIDESの記録を次のように直した。
- 矢：上下の端の外から列で飛来する弾で、射手はいない。FROM FOUR SIDESの矢・Noizの弾と同じく`hazard`・`projectile`とした（inferred）。
- safe-band：x・vxだけを持ち、描画も接触判定もない帯。記録の注記どおりterrainの物体ではないので役割を外し、FROM FOUR SIDESのsafe-areaと揃えた（inferred）。矢の列の生成は`nextArrowTicks`のtimerで起きるので主体をnullとし、safe-bandは空きの条件へ移した（explicit）。
- 毎frame無条件に行う帯と矢の移動2行は、きっかけを`state_threshold`からnullにした（2026-11-05の決まり、explicit）。
- 場の端：`bounded`・`unbounded`から`bounded`だけにした。矢の画面外での除去だけをunboundedとしない多数の記録（boundedだけが385記録）とFROM FOUR SIDESに揃えた（inferred）。全記録でのunboundedの使い方（60記録がboundedと併用）は揃っておらず、今回は扱っていない。
- 難度：記録には総称の`difficulty`の上昇しかなかったが、原資料では列の空きの幅（`rnd(10,40)/sqrt(difficulty)+10`）・列の間隔（`rnd(60,90)/sqrt(difficulty)`）・矢の速さ（`difficulty*2`）に効く。状態2つ（gap-width、wave-wait）と難度の変化3つを加えた（explicit）。FROM FOUR SIDESと同じ3つの効き方である。
- 得点の違い（FOURは画面外へ抜けた矢1本ごと、TWOは矢の生成ごと）と、接触時の処理の違い（FOURは自機を消す、TWOは終了だけ）は原資料どおりで、変えていない。

FROM FOUR SIDESには`rule:pass through gap`を付けた（basis=survey、inferred）。

**事実**：Atlasを作り直し、距離は0.408で互いの1位になった。残る差はInput（入力）、Scoring（得点のきっかけ）、Interactions（得点と接触の処理）で、どれも原資料どおりの違いである。似ている作品3本が変わったのは521中10。4検査、Atlasの試験、ブラウザ試験10本は全てexit 0。

### 近さを点検する組の候補を機械で出す試行

著者の問い（2026-11-06）：「今までのようにこの2つは近いべき、この2つが近いのはおかしい、というような検査はエージェントが可能なものか？」。調査者は、1組の判定（距離をカテゴリに分け、差をルールの違い・記録の不揃い・付け漏れ・計算の性質に分ける）はエージェントでできるが、どの組を調べるかの発見は距離に使っていない手がかりが要ると答え、機械で出せる3つの手がかりで上位20組ほどを読む試行を提案した。著者の判断：「試行せよ」。

**事実**：[scripts/audit-pair-candidates.py](../../scripts/audit-pair-candidates.py)（標準ライブラリのみ、何も書き込まない。2回の実行で同じ出力）で、ゲーム単位の距離（最も近い変種の組）から次の候補を出した。
- 題名：題名に珍しい語（題名4つ以下に出る語、4文字以上なら1語の題名の中も見る）を共有し、互いの10位以内にない組。372組。
- タグ：珍しいMechanic tagsのtoken（8作品以下）を共有し、互いの10位以内にない組。320組。
- 少ないtoken：互いの3位以内の組で、近さ（重み×(1-距離)の和）の60%以上が、2つの作品を合わせて2 token以下のカテゴリから来るもの。356組。

**事実**：各手がかりの上位から計20組を、記録の要約とカテゴリ別の差で読んだ（原資料までは読んでいない）。

| 手がかり | 組 | 読み |
| --- | --- | --- |
| 題名 | Noiz2（Java）—Noiz2sa（0.742） | 同じ系列。入力（マウスと方向キー）、自動ロックのlaserと手動の射撃、減速の操作はルールの違い。壊した敵の弾が星に変わる同じ仕組みを、Noiz2は役割の変化（弾→collectible）、Noiz2saは生成と変換で書いていて、記録の不揃いの候補 |
| 題名 | Noiz（WonderSwan）—Noiz2（Java）、SPIKE SIDE—SPIKE TUBES、CLEAN ROBO—CLEANER、PUMP PRESS—TAPPUMP、ORBIT GRAZER—Orbit Jumper、LeftRedRightBlue—ROW LEFT RIGHT | 題名の語が偶然重なっただけで、ルールが違う。遠いのは妥当 |
| タグ | WIPE BLADE—WIPER（weapon:wipe） | 拭く武器だけが共通で、他は違う。ただしWIPE BLADEの押す操作は「wipe攻撃にし、次の回転方向を反転する」のに目的がattackだけで、reverse_stateが付け漏れの候補（PERISCOPE PINGのshoot・reverse_stateと同じ形） |
| タグ | RPS—BOMB UP（weapon:blow off） | 吹き飛ばしだけが共通。RPSの押す操作（右のレーンへ移り、手の種類が循環する）の目的reverse_stateは、反転ではなく循環なので、付け誤りの候補 |
| タグ | TWO FACED—UD CAVE、BALLS BOMBS—HOPPING P、CLEAN ROBO—SQUARE BAR、COUNTER B—REFLECTOR、D FIGHT—SMOKE G | 珍しい仕組みを1つ共有するが、他のルールはほぼ全て違う。遠いのは妥当（タグの重み0.5で1 tokenなので、1つの共有では近くならない） |
| 少ないtoken | snowdrop—WallAll（0.500）、PRESS M—R RING（0.522）、HOPPIN HAZARDS—thread（0.402） | マウス（または保持）で自機を動かして避けるゲーム同士。近さはInput・Actions・Purposeの「入力で自機を動かす」の一致から来る。HOPPIN HAZARDSとthreadは、自機の大きさが危険と得点に効く点も共通で、近いのは妥当と読める |
| 少ないtoken | boxpress—ocwalls（0.625）、SPRINGING TREE—FROM FOUR SIDES（0.529） | 記録が薄い側（boxpressはInteractionsが空で、既知の未解決。SPRINGING TREEは原資料がなく著者の言明だけの記録）が、移動の一致だけで近くなっている。計算の性質と記録の薄さによる |
| 少ないtoken | JUGGLING ACT—TOSSED HUMANS SPLIT OVER（0.765） | 近さは得点（接触）と終了（全て失うと終了）の一致から来る。跳ね返して落とさない題材は共通で、近いのは妥当と読める |

**事実**：「入力で自機を動かす」は、Inputの`signal>action=…>move`、Actionsの`action=move|…`、Purposeの`purpose=move`の3か所に出る。tokens-1.1と同じ考えで、分類を言い直すだけの`purpose=<value>`も出さない試算をした。406 tokenが消え、似ている作品3本が変わるのは521中296。上の組の距離は0.1ほど広がるが、互いの順位はほとんど変わらなかった（snowdrop—WallAll 3→4位、SPRINGING TREE—FROM FOUR SIDES 1→1位）。全体の入れ替わりに見合わないので、採らない方がよいと読んだ。

**解釈（調査者）**：
- 題名の手がかりは偶然の一致が多く、当たりは系列の作品（Noizの系列）に限られた。珍しい語の共有から、系列や移植の関係が分かる組に絞る必要がある。
- タグの手がかりは、組そのものは「1つの仕組みだけ共通」で遠いのが妥当なものが多かった。ただし読む途中で、目的の付け漏れ・付け誤りの候補が2件見つかった。組を判定するより、珍しい仕組みを持つ作品の記録を読み直すきっかけとして使える。
- 少ないtokenの手がかりは、記録が薄い作品（boxpress、SPRINGING TREE）を見つけた。移動の一致だけで近い組は、ジャンル（自機を動かして避ける）として妥当なものも多い。
- 20組のうち、すぐ直す候補は3件（Noiz2とNoiz2saの書き方、WIPE BLADEとRPSの目的）。他は妥当か、既知の薄い記録だった。著者が選んだ5組では5組とも直す所があったのに比べ、機械の候補は当たりが少ない。

#### 試行で出た3件の確認（2026-11-06）

著者の指示で、3件を原資料で確かめて直した。

**事実**：
- Noiz2（Java）の保存source（BulletmlManager.wipeBullets、Ship.addBonusWiped）では、壊した敵の範囲（(種類+1)×5120、マンハッタン距離）にある親のある弾ごとに、置き場の別のBonusをその位置と速さで出し、弾自体は`x = NOT_EXIST`で消す。同じ個体の役割は変わらない。PocketCosmo版の同じ箇所も同じだった。2記録とも役割の変化を外し、相互作用wipe-to-star（敵が壊れると弾を消して星を出す）を加え、変換を弾→星と星→点の2つに分けた。Noiz2saの記録（wipe-to-bonus、2つの変換）と同じ書き方になった。
- WIPE BLADEの保存mainでは、押すと攻撃（isWiping）と同時に`bladeDir = -bladeDir`で刃の回転方向が反転し、その後の刃の動きと攻撃の弧の届く先が変わる。目的にreverse_stateを加えた（inferred）。
- RPSの目的reverse_stateは、著者のタグ`on pressed:reverse state`（写し、explicit）による。タグの説明は「物の方向、通路の状態、通るレーン・フィールド、極性」を挙げ、RPSの押す操作はレーンを移る。付け誤りの候補は外れで、変えなかった。

**事実（Atlas）**：Noiz2（Java）—Noiz2saは0.742から0.613になった（互いの10位以内には入らない。入力、ロックの仕組み、減速の操作が違う）。Noiz2—Noiz（Java）は0.591から0.540。WIPE BLADEの近い3本はATTT・timber-test・EARTH DEFENSE STICKSから、WIPER（0.672）・THRUST STRAFE・EARTH DEFENSE STICKSになった。似ている作品3本が変わったのは521中7。

**未解決（調査者の読み）**：同じ2作では、星1個の点（bonus-value）の種類がNoiz2で`multiplier`、Noiz2saで`score`、残機がNoiz2で`health`、Noiz2saで`inventory`と分かれている。記録全体でも、残機らしい状態は`inventory` 25・`health` 18、星や敵の1個の点らしい状態は`score` 21・`multiplier` 4に割れている。2作だけ揃えると他の記録とずれるので直していない。どちらに揃えるかは語彙の判断で、著者に委ねる。
