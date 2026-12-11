# Atlas token点検：不適切な要素と自明な要素

2026-10-23。著者の依頼（「今まで議論してきたような、不適切な要素、自明な要素の問題が無いか、KB全体を確認できるか」）で、Atlasが比較に使う第1段階の記録とtoken（feature `stage1-core-sets-v1/tokens-0.4`、523 variant）を点検した。KBの文章ページ（原則・著作など）は範囲外とした。

試行3の確認中に見つかった問題は4種類だった。

1. 実装上の都合：jsgame256のやり直し
2. 自明・重複：入力と操作、アイテムの取得と資源変換
3. ありふれた要素
4. 語彙の意味のずれ：`timeout`、種別timeの状態、取得を表す`destroy`

この4つの観点で、全tokenを機械的に洗い出し、件数の多いものから原資料の記録の行を読んで確かめた。記録・生成物・ビューアは、この点検では変えていない。

「事実」は記録と生成物から数えた値、「解釈」はエージェントの読み、「判断事項」は著者に決めてもらう点を示す。

## まとめ

| # | 問題 | 規模 | 推奨 |
| --- | --- | --- | --- |
| 1 | `timing=sequence`（表示「Order matters」）の中身が1フレーム内のプログラムの処理順 | 254 variant（49%）。記述255行中252行が処理順 | Atlasのtokenから外す（記録は変えない） |
| 2 | プレイヤーが取得するアイテムの役割がresourceのとき、「The player destroys a resource」になる | 60 variant | 表示と名前の扱いを、collectibleの取得と同じにする（原資料の確認つき） |
| 3 | プレイヤーの実体が持つtarget役から「A hazard destroys a target」などが生じる | 「A hazard destroys a target」だけで125 variant | 表示の改善を検討。token定義（案d）は変えない |
| 4 | 自明な重複（操作の種類、状態の存在、得点のきっかけ） | 構造的に全体 | 名前では対処済み・一部残り。距離での二重の数え方は現行のまま |
| 5 | ほぼ全作品が持つ要素 | 90%以上が7種類 | 現行のまま（名前からは除外済み） |
| 6 | `timing=duration`に、遊びの時間と内部カウンターが混在 | 189行 | 記録側の見直し候補（BACKLOG） |
| 7 | 内部の計時（敵の出現間隔など）が「The game changes a timer」に入る | 111 variant | 現行のまま（実際の制限時間と区別できない） |

## 1. 実装上の都合：`timing=sequence`（推奨：Atlasから外す）

**事実**
- Space/Timeの`timing=sequence`は、記録の`time.data.timing_dependencies`のうち、categoryが`sequence`の行から作られる。
- 523 variant中254が持つ。
- 記述255行のうち252行が、1フレーム内の処理順の説明だった。例：
  - 「stage→field→ship→bonus→shotの更新順」（2作品）
  - 「壁生成/先行加点→壁移動/描画→player移動/…→倍率表示」（UD CAVE）
  - 「floors match before balls transition」
  - 「point movement/new red draw before all line endpoint scroll and collision」（CROSS LINE）
- [データ方針](games/mechanics-data-plan.md)は、`timing_dependencies`のcategoryの語彙に`sequence`を挙げるだけで、プレイヤーに順番が問われる規則か、処理の順かを定めていない。
- 調査では、同じフレームに起きる出来事の前後を確かめた結果を、この欄に記録してきた。

**解釈**
- 処理順は、記録の正確さを支える情報として有用である。しかし、プレイヤーが体験する規則の特徴ではない。jsgame256のやり直しと同じく、実装の都合が比較に入っている。
- 49%の作品が持つため、名前には出ない（全体の30%以上の要素は名前から除外）。距離では、これを持つ作品どうしを少し近づけている。

**影響の試算**
- このtokenを外すと、似ている作品3本が変わるのは523中64（12%）。3本の重なりの平均は0.96。

**判断事項**：Atlasのtokenから外すか（feature `tokens-0.5`、記録は変えない）。プレイヤーに順番が問われる規則（例：入力の順番、`temporal_mode`の`sequence_sensitive`）は別の欄にあり、影響しない。データ方針で`sequence`の意味を明確にするかは、KB保守として別に判断する。

## 2. resource役の取得（推奨：表示と名前をcollectibleと同様に）

**事実**
- 「The player destroys a resource」は60 variantが持つ。
- 抜き出した行は、コイン・ドット・ボーナスの取得だった（GRAVELER: coin-recovery、MONJUM: coin-collect、ZOOM IO: bonus-contact、CLEAN ROBO: collect-garbage、LEFT RIGHT HAND RULE: collect-dot）。
- きっかけは衝突45、回収5、接近4。

**解釈**：取ったものが、collectibleではなくresourceの役割で記録されている場合で、試行3の判断9と同じ問題である。ただし、resourceの除去には、取得以外（資源の消費・破壊）も含まれうる。

**判断事項**：
- 60件の行を原資料で確かめた上で、取得であれば表示を「The player picks up a resource」にする。
- 名前を選ぶとき、取得の観点に含める。

## 3. 役割の分割による誤解（推奨：表示の改善を検討）

**事実**
- 1つの実体が複数の役割（例：player＋target）を持つと、役割ごとにtokenを作る（試行1の著者判断、案d）。
- 「A hazard destroys a target」（125 variant）は、行の多くが「危険物がプレイヤーを倒す」だった（DRUNK TILT: wall-hit、YOU HAVE ONE SHOT: bullet-hits-player、Blasnake: head-fatal）。
- 同じ行から「A hazard destroys the player」も作られる。

**解釈**：tokenの定義としては意図どおりである。ただ表示だけを見ると、プレイヤー以外の標的が壊されるように読める。

**判断事項**：表示で役割の重なりを示すか。例えば、プレイヤーと同じ実体から作られたtarget役のtokenには「(the player as a target)」を添える。token定義は変えない。

## 4. 自明な重複（現行のまま、一部は名前で対処済み）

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

## 5. ありふれた要素（現行のまま）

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

## 6. `timing=duration`（記録側の見直し候補）

**事実**
- 189行のうち、処理順の語を含む記述は62行。
- 遊びの時間を述べる行がある：「早く拾うほど点が大きい」（downward）、「この間に別の色を壊すと倍率が上がる」（SPEED BARRIER）。
- 内部カウンターを述べる行もある：「被弾60、毎frame描画前--」（ORBIT GRAZER）、「shotは2 tickごと」（SIDE SHOT BOOSTER）。

**解釈**：内部カウンターの多くは、無敵時間・連射間隔などプレイヤーが感じる時間でもあり、一律には外せない。

**推奨**：KB保守の候補として、durationの行を「遊びの時間」と「実装の計時」に分けるかを判断する。Atlasは現行のまま。

## 7. 内部の計時（現行のまま）

**事実**
- 「The game changes a timer」（`interaction=none|modify_state|state:time`）は111 variant。
- 敵の出現間隔（DARK SORT: spawn-timer、JUMP ON: enemy-spawn-clock）や爆発までの時間（FLIPBOMB）のほか、実際の制限時間（CircleCycle: time-left 5000）も含む。

**解釈**：tokenからは区別できない。出現の間隔は難易度・テンポを決める規則でもある。

**推奨**：現行のまま。

## 問題がなかったもの

- 「A loss does not end the run」（282 variant、54%）：残機を失っても続く、倍率が下がるだけ、など。いずれも遊びの規則だった。
- 衝突・回収・接近による得点・破壊の主要な相互作用（「The player scores」「A projectile destroys a target」など、件数上位40種）：表示と記録の行の内容は一致していた。ただし2・3の表示上の問題は除く。
- 「The game destroys a target / hazard」（画面外に出た物の後始末）：試行2で著者が現行のままと判断した項目で、今回も変えない。
- やり直し・初期化の語を含む行（51 variant）：jsgame256の5作品以外は、残機制の復帰（restart-life 36行）、ステージの再設定、倍率のリセットなど、遊びの規則だった。

## 判断事項の一覧

1. `timing=sequence`をAtlasから外すか（推奨：外す）。
2. resource役の取得60件を原資料で確かめ、表示と名前の扱いをcollectibleと同じにするか（推奨：する）。
3. 役割の分割から生じたtarget役のtokenに、表示で注記を付けるか。
4. 名前で、得点のきっかけと得点の作用を1つの観点にするか。
5. `timing=duration`の行の分け方と、データ方針での`sequence`の意味を、KB保守の候補（BACKLOG）にするか。

## 方法

集計スクリプトは作業用に一時的に作ったもので、リポジトリには入れていない。

- 全tokenの出現率を数えた。
- 異なるカテゴリのtokenの組で、一方を持つ作品の95%以上が他方も持つ組を、件数15以上で抜き出した（76組）。
- やり直し・初期化の語、得点を0にする効果を検索した。
- `timing`の記述を、処理順の語（before/after、→、更新順など）で分類した。
- 件数上位40種の相互作用tokenについて、作品をランダムに選んで記録の行を確かめた。
- tokenを外したときの影響は、生成器の距離関数と近傍の順位付けをそのまま使って試算した。

## 判断の反映（2026-10-23）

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


## 追補：規則によるプレイヤーの除去（2026-10-23）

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

## 追補：時間の難度変化とtarget役（2026-10-24）

著者の問い：「Timer decreases over play が付与されているゲームは本当にタイマーを減らしているか？ また A weapon destroys a target は当たり前では？」。調べた結果に3案を示し、著者は推奨どおり「(a)(b)(c)」とした。

**事実（直す前）**
- 「Timer decreases over play」（`difficulty=decrease|state:time`、72 variant）の対象は、約8割が次の出現までの待ち（出現間隔）だった。残りは効果の継続時間（無敵・power・爆発）、時間制限（B MATH、DRAFT LINE）など。タイマーが減るのではない。
- 「increase」側（26 variant）も、27行のうち25行は待ちが短くなる変化だった（記録者が「頻度が上がる」の意味でincreaseとしていた）。同じ現象が2つのtokenに分かれていた。2行は経過時間ticksそのものをtargetにしていた。
- 「A weapon destroys a target」（99 variant）は、95 variantで同じ行から「A weapon destroys an enemy / a hazard」なども作られていた。`target`役は作用を受ける物に広く付く補助の役で（557実体、82%は他の役も持つ）、役ごとにtokenを作る規則（試行1、案d）が重複を生んでいた。target役のtokenは全体で1,684件が重複していた。

**反映**
1. **(b) 記録**：[記録方針](games/mechanics-data-plan.md)に、directionはtargetの値の向き（time分類では、待ち・間隔・継続時間の長さの向き）と定義した。原資料を読み直し、25行をdecreaseにし、ticksをtargetにしていた2行を変わる値へ付け替えた（COMMANDMISSILEは算出値の発射間隔を状態に加えてdecrease、PONGPECTORはball数のincrease）。DANCE ON RADARの間隔は詰まっては戻るのでcycleにした。一覧は[メカニクス記録の索引](games/mechanics/README.md)の2026-10-24の項。
2. **(a) 表示**：time分類の難度変化を「Waits and durations get shorter over play」（longer、cycle、adaptも同じ形）と表示する。
3. **(c) token**：役を単独の役に分けるとき、実体が他の役も持つなら`target`を外す（生成器0.7.0、feature `tokens-0.6`）。targetだけの実体は残す。役の集合をそのまま使うtoken（資源変換・役の変化）は変えていない。

**作り直し後**
- `difficulty=decrease|state:time` 94 variant、`increase|state:time` 0、`cycle|state:time` 1。
- 「A weapon destroys a target」は4 variant（targetだけの実体）。
- 「(the player)」の印が付くtokenは155 variant・748件から34 variant・201件に減った。多くは「A hazard destroys the player」など、直接の形になった。
- 似ている作品3本：522中88で変わった（重なりの平均0.94）。
- 群：細かい段33（確か26）、中間43（10）、粗い段40（15）。中間の段の確かな群が15から10に減った。

**検査**：`tests/atlas-build.py`にtarget役の扱いの固定例を加え、「(the player)」の印の固定例を別の役（shield）で作り直した。`tests/mechanics.cjs`に時間の難度変化の表記を加え、「(the player)」の表示の検査を規則の構造で行うようにした。

## 追補：回復・やり直しの慣習（2026-11-05）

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
