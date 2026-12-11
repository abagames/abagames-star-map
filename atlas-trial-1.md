# Atlas 試行1の報告：特徴・距離・近傍

2026-10-22。[拡張案](atlas-extension-plan.md)の「次の作業」試行1の報告。`stage1-core-sets-v1` profileで実523 variantの特徴token・距離・近傍をオフライン生成した。射影・Axes・UIは含めない。確認事項はすべて著者判断済み（2026-10-22、末尾「著者に判断を仰ぐ事項」）。

この報告はKBから派生したビューアの作業記録であり、個別ゲームのメカニクスを確定する資料ではない。以下、「事実」は生成物と記録から数えた値、「解釈」はエージェントの読み、「未確定」は決まっていない点を示す。

## 経過

1. 初回生成（feature版 `tokens-0.1`）で、Interactionsの役集合をまるごと1語にする定義では、最も重いカテゴリがほぼ一律の罰点になることが分かった。また、チェック記録のID取り違えで2件が除外された。
2. 著者判断（2026-10-22）：
   - **Interactionsのtoken定義を案(d)へ変更する。** 役集合を単独の役に分け、actor・trigger・operation・targetの組を2つの骨格の断片（`actor役|operation|target`、`trigger|operation`）に分ける。feature版を `tokens-0.2` に上げた。
   - **チェック記録のID取り違えを修正する。** BREED CとCATAPULTの該当slotを原資料で再確認してから、[項目別チェック](games/mechanics/stage1-checks.json)のrecord_idsを直した。
   - **別game_idの移植版（Noiz・Noiz2）はregistryの区分のまま扱う。**
3. 以下の数値は、判断を反映した `tokens-0.2` の生成物によるもの。初回の値は「初回（tokens-0.1）との比較」にまとめた。その後、試行2の著者判断（2026-10-23）でメニューの一時停止をtokenから外し（`tokens-0.3`）、4作品のactionを記録側で分割した。現在の生成物はtokens-0.3で、変化は[試行2の報告](atlas-trial-2.md#判断の反映2026-10-23)に記録した。

重み・profile・他カテゴリのtoken定義は、案から変えていない。

## 生成物と再現

```sh
python3 work-star-map/scripts/build-atlas.py      # data/atlas/ の5ファイルを生成（標準ライブラリのみ、数秒）
python3 work-star-map/tests/atlas-build.py        # 人工データの固定例と生成物の構造検査
python3 work-star-map/scripts/analyze-atlas.py    # この報告の集計（カテゴリ別・語彙版・粒度・重み±20%）
```

- `work-star-map/data/atlas/`：manifest.json、variants.json、features.json、distances.json、neighbors.json（計約20MB）。同じ入力から2回生成して出力が一致すること（決定的）を確認した。ビューアはまだ読まない。
- 入力：正規調査JSON 523件、項目別チェック、[語彙](games/mechanics/vocabulary.json)、registry、schema、`data/works.json`。全523件で、記録の実hashとチェック記録の`record_sha256`が一致した。正規調査JSONは書き換えていない。
- 参照検査は[scripts/check-game-mechanics.py](scripts/check-game-mechanics.py)の`validate`を各記録に適用した（全件合格）。
- 生成物・変更はコミットしていない。

## 生成数・配置候補（事実）

| 項目 | 数 |
| --- | --- |
| variant（チェック記録の全件） | 523（509 game） |
| 配置候補（8カテゴリがknown_present/known_absent、Actionsに確認済み行動、参照検査合格） | **523**（509 game） |
| 除外 | 0 |
| 著者の言明だけの記録（PingPongDash、SPRINGING TREE、BOUNCY BALLS、ROBOT SWARM） | 4件とも配置候補（2026-10-22著者判断どおり）。variants.jsonの`author_statement_only`で区別 |

### チェック記録の修正（2026-10-22、著者指示）

| variant | slot | 修正前 | 修正後 | 原資料での再確認 |
| --- | --- | --- | --- | --- |
| BREED C `web-d9eee26c-standard` | main_interactions | `small-group-penalty`（同じ記録の得点eventのID） | `small-group-press` | main.js：つながりが4未満のtapで`addScore(-tec)`と`addGrid()`を2回、盤外のtapでも`addGrid()`を2回呼ぶ。記録の行の内容と一致した。 |
| CATAPULT `web-b1bc7390-standard` | same_instance_changes | `bar-passed`（同じ記録のstate変数のID） | `bar-reward-spent` | main.js：barは通過で1回だけ`passedCount*10`を加点して`isPassed`になり、ballが乗ったときも`isPassed`になる。記録の役変化（`target`を失う）と一致した。 |

両slotの`reason`末尾に、修正と再確認の記録を追記した。記録本体は変えていないので、`record_sha256`はそのまま。修正後、メカニクス検査（524記録）は合格した。チェック記録のhashを固定していたのはAtlasのmanifestだけで、これは再生成した。

## 根拠規則で外したtoken（manifestの`tokens_excluded`・`label_rows`と同じ）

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

## 実装上の解釈（案の変換表を具体化した箇所）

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

## カテゴリ別の働き（事実と解釈）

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

## 語彙版の混在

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

## 記録の粒度差

事実：

- tokenを生んだ行の数は、中央値35（最大125）。拡張案の「主要な行の数（中央値約22、最大93）」とは数え方が違う（ここではmapping・state変数・各effectを含む）。
- 最近傍距離との順位相関は、token数で0.102、行数で0.011。最近傍距離の中央値は、token数が下位1/4の記録で0.444、上位1/4で0.484。
- token数が下位1/4の記録の上位3近傍のうち、64%は同じく下位1/4（基準25%）。

解釈：集合Jaccardは、粗い記録を一律に近く出してはいない。ただし、粗い記録どうしを互いの近傍に選びやすい。代表ペアの照合（LONG EDGE WINS↔MAGNETIC ACTION）では、小さい記録どうしの近さは汎用的なtoken（方向キー、固定画面、stage制）で説明され、遊びの中身の類似ではなかった。

## 代表ペアの照合（原資料に戻った確認）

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

## 重みを±20%変えたときの上位3近傍の重なり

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

## 初回（tokens-0.1）との比較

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

## 著者に判断を仰ぐ事項

1. **カテゴリをまたぐ要約**：得点event・変換がinteractionを要約する場合も、ScoringとResource conversionに別tokenとして入れる現行の扱いでよいか。→ **著者判断（2026-10-22）：現行のまま（案A）。** 試算では、要約の行を外すと69 variantのScoringが空になり（不存在の捏造）、Interactionsから加点の断片を外しても上位3近傍の入れ替えは5%程度だった。
2. **語彙版の対策**：0.3の追加値の影響は、29件中7件で1本ずつ入れ替わる程度。現状のまま（manifestに記録）とするか、追加値を寄せた比較を採るか、0.1/0.2記録の再確認をするか。0.1の偏りは、調査バッチ・共通ライブラリと分離できていない。→ **著者判断（2026-10-22）：現状のまま（案A）。** 補足の試算：jsgame256の作品群は0.2の記録でも上位3近傍の89%が同じ作品群で、0.1の偏りの主因は語彙版より作品群の構造の類似と読める。html5/mglの作品群の0.1の偏りは、版とバッチの癖を区別できない（未確定）。
3. **分類値がnullの行**：difficulty direction等がnullの6行を外し、配置を維持した扱いでよいか。→ **著者判断（2026-10-22）：現行のまま（案A）。** 6行を原資料で再分類する案（HEAD RUSH・METEORITEのcycle候補、UD CAVEの行分割、Suzuriの開始時設定の扱い、Comraidの方向、lineartのscope）は採らなかった。
4. **生成物のサイズ**：計約20MB。生成物をリポジトリに入れるか、生成手順だけを残すか。→ **著者判断（2026-10-22）：リポジトリに入れる。**
5. **後始末の断片**（新しい観察、急ぎではない）：Interactionsの共有のうち`trigger_op`とactor=noneの断片が6割を占め、遊びの違う組を近づける例がある。いまは定義を変えず、試行2で近傍と射影を見てから対策の要否を判断する、という順でよいか。→ **著者判断（2026-10-22）：その順でよい**（試行2の報告で判断材料を出す）。

以上で試行1の確認事項はすべて決まった（2026-10-22）。tokens-0.2の生成物を試行1の結果とし、試行2（射影・Axes）へ進む。

## ファイル

- 生成器：[scripts/build-atlas.py](scripts/build-atlas.py)（generator 0.2.0-trial1、feature `stage1-core-sets-v1/tokens-0.2`）
- 検査：[tests/atlas-build.py](tests/atlas-build.py)。案の固定例のうち、UI・Axes以外を検査する。
  - 同一特徴なら距離0。{a,b}と{b,c}で2/3。片側が空なら1、両側が空なら分母に入れない。
  - 未確認slotは除外。詳細だけの未調査なら配置可。範囲外の追加では変わらない。効果が自由文だけなら補修へ戻す。
  - ローカルIDやメタデータの変更では変わらない。役変化の向きを区別する。describesを二重に数えない。
  - 根拠規則、ラベル判断、チェック記録のID不一致。
  - 生成物の対称性・値域・対角0、近傍のgame重複除去、tokenの根拠Pointer。
- 集計：[scripts/analyze-atlas.py](scripts/analyze-atlas.py)
- 生成物：`data/atlas/`
