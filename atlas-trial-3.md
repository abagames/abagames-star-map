# Atlas 試行3の報告：群・群の名前・規則の量×孤立度

2026-10-23。[拡張案](atlas-extension-plan.md)の「次の作業」試行3の報告。試行2までの生成物（feature `stage1-core-sets-v1/tokens-0.3`、projection `umap-precomputed-0.2`、523 variant）は変えていない。元の距離から群（クラスタ）を作り、群ごとに偏っているtokenで群の名前を付け、Axesの候補として規則の量と孤立度を計算した。報告の時点ではビューアのUIを変えていない。確認事項は2026-10-23にすべて案のとおり著者判断を受けた（末尾「判断の反映」）。本文の数値は判断前（clusters-0.1）の値で、群の分け方・確かさ・軸の値は判断後も変わらない。

この報告はKBから派生したビューアの作業記録であり、個別ゲームのメカニクスを確定する資料ではない。「事実」は生成物から数えた値、「解釈」はエージェントの読み、「未確定」はまだ決まっていない点を示す。

## 生成物と再現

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

## 群（事実）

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

### 確かさ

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

### 2Dとの整合

群に属するvariantについて、近い5点のうち同じ群の点の割合を、2D（UMAP）と元の距離の両方で測った。偶然に同じ群が入る割合（群の大きさから計算）とも比べた。

| 段 | 2Dの近い5点 | 元の距離の近い5点 | 偶然 |
| --- | --- | --- | --- |
| h0.50 | 0.417 | 0.558 | 0.009 |
| h0.60 | 0.461 | 0.591 | 0.024 |
| h0.65 | 0.530 | 0.642 | 0.055 |

- 事実：2Dでも、近い5点の4〜5割が同じ群だった。元の距離の値の75〜83%に当たり、偶然の値よりはるかに高い。
- 解釈：群は2D上でもおおむね固まって見えるので、Mechanicsに薄い領域として描く案は成り立つ。ただし半分前後の点は近くに別の群の点がある。領域の輪郭は重なりを許す形がよい。

### 境界の作品

- 境界の作品は「自分の群のメンバーより、別の群のメンバーに平均で近い作品」と定義した（silhouetteが負）。
- 該当数：h0.50は165件中2件、h0.60は318件中29件、h0.65は394件中71件。
- 試行中の変更：当初は「群外の最も近い1作品が、群内の平均距離より近い作品」としていた。この定義だと、例えばh0.60-03では20作品全員が境界になったので変えた。

## 群の名前（事実と照合）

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

### 原資料での照合（4群と最大の群）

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

## 規則の量×孤立度（事実）

- **規則の量**：確認済みの異なるtokenの数。最小20、中央値52、最大202。
- **孤立度**：同じgameを除き、最も近い3作品（Nearestと同じ選び方）への元の距離の平均。最小0.218、第1四分位0.428、中央値0.501、第3四分位0.567、最大0.747。523件すべてで計算でき、nullは0件。

### 相関（Spearman、523 variant）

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

### 両端の作品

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

## 著者に判断を仰ぐ事項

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
   - (ii) 得点の`timeout`：表示だけを「時間・距離で加点（timeout）」に変えるか、語彙の定義の確認を[データ方針](games/mechanics-data-plan.md)側のKB保守として別に扱うか。記録は変えていない。案：表示の書き換えを行い、語彙の確認をBACKLOGの候補にする。
4. **規則の量×孤立度の採用**：相関は目安を満たした。ビューア第2版で、Axesの選択肢に出すか。
   - 出す場合は、軸の説明に次を明記する。
     - 孤立度は調査済み作品の中での相対値で、ブラウザ作品の多さの影響を受ける（年との相関−0.27）。
     - Noveltyではない。
   - 案：出す。既定の軸は今のまま（Signal variety × Automation）。
5. **境界の作品の定義**：試行中に、平均距離の比較（silhouette）に変えた。この定義でよいか。

## 判断の反映（2026-10-23）

著者は5項目すべてを案のとおりとした。

1. **切る高さと最小の大きさ**：0.50 / 0.60 / 0.65、異なるgame 3本以上のまま。ビューアでは、遠景で粗い段、拡大につれて中間・細かい段を出す。
2. **不安定な群**：名前を付けず、灰色の薄い領域で示す。群のカードは開け、不安定であることと最も崩れた条件を示す。
3. **名前の書き方**：
   - (i) 生成器でInputとActionsを1つの観点として扱うようにした（clusters `clusters-0.2`）。名前の残りに得点・終了・作用などが入る。例：h0.60-03は「長押しで動く／プレイヤーが得点を変える／衝突で終わる」。群の分け方・確かさは変わらない。
   - 残る重複：得点の`score_trigger`と作用の`trigger_op=…|score`も、同じ事実を別カテゴリで述べる。例えばh0.65-01・h0.65-05では、名前の3件中2件がこの組になる。今回の判断の範囲外なので変えていない。
   - (ii) ビューアの表示を変えた。得点の`timeout`は「Scores over time or distance (timeout)」、作用の`timeout`は「A timer (timeout) causes …」（同日、tokenの表示全体を短い英文に改めた。DESIGN.md「表記」）。語彙の確認は、[BACKLOG](../BACKLOG.md)の「Verification and coverage」に候補として加えた。記録は変えていない。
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
10. **token点検**（同日）：不適切な要素・自明な要素を全体で点検した。判断と反映（`timing=sequence`の除外、feature `tokens-0.5`など）は[token点検](atlas-token-audit.md)に記録した。

ビューア第2版も同日に実装した。詳細は[DESIGN.md](DESIGN.md#mechanics--axes-第2版群と似ている理由--2026-10-23)。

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

## ファイル

- 群と試行中の軸：[scripts/build-atlas-clusters.py](scripts/build-atlas-clusters.py)（clusters `clusters-0.1`、標準ライブラリ）
- 上流の生成器：[scripts/build-atlas.py](scripts/build-atlas.py)は古い`clusters.json`も消すようにした。[scripts/build-atlas-layout.py](scripts/build-atlas-layout.py)は、layoutsを書き直すとき`clusters.json`とmanifestの試行3の項目を消す。
- 検査：[tests/atlas-build.py](tests/atlas-build.py)に次の固定例を追加した。
  - 同じtokenの作品は同じ群になる。
  - 全員が持つtokenは名前にならない。
  - 同じgameだけの群は数えない。
  - 同じ特徴の作品の孤立度は0。
  - 比較相手が3本未満ならnull。
  - 段は入れ子になる。
- 検査：生成物の構造検査（1つの段で重複しないメンバー、群に属さない作品との合計、名前tokenの件数、親子の包含、試行中の軸の値、hash）も追加した。
- 生成物：
  - `data/atlas/clusters.json`（新規）
  - `layouts.json`の各variantのAxesに`rule_count`・`isolation`、`axis_ranges`と`trial_axes`を追加
  - manifest.jsonに`clusters_version`・`clusters`（方法・数・2Dとの整合）・`trial_axes`（定義・相関・`selectable: false`）を追加
