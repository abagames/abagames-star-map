# Atlas 試行2の報告：射影とAxes

2026-10-22。[拡張案](atlas-extension-plan.md)の「次の作業」試行2の報告。[試行1](atlas-trial-1.md)の結果（feature版 `stage1-core-sets-v1/tokens-0.2`、523 variant）からMechanicsの2D射影（UMAP）と初期Axesの値を作り、`layouts.json` に保存した。ビューアのUI変更は含めない。確認事項はすべて著者判断済み（2026-10-23、末尾「著者に判断を仰ぐ事項」と「判断の反映」）。本文の数値のうち、射影・platform・後始末の断片の節は判断前（tokens-0.2、n_neighbors=15）の値で、判断後の値は「判断の反映」にまとめた。

この報告はKBから派生したビューアの作業記録であり、個別ゲームのメカニクスを確定する資料ではない。「事実」は生成物から数えた値、「解釈」はエージェントの読み、「未確定」は決まっていない点を示す。

## 生成物と再現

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

## Mechanicsの射影（事実）

- 行列の検査：有限・対称・対角0・値域0〜1をすべて満たした。nullの置き換えはしていない。
- 条件（N≥5、異なるgame≥3）を満たし、523件すべてが`projected`。`projection_failed`は0件、同じ座標の重なりも0件。
- パラメータ：precomputed距離、2成分、n_neighbors=15、min_dist=0.1、random_state=42（案の試行値）。
- 警告：「random_stateを指定したので並列化しない」「precomputedなのでinverse_transformは使えない」の2つだけ。グラフの切断の警告は出なかった。

### seedを変えたときの近傍の一致

元の距離空間でのk近傍（他variant）と、2D上のユークリッド距離でのk近傍が、平均でどれだけ一致するか。無作為に選んだ場合の一致は、k=10で0.019。

| seed | k=3 | k=10 | k=15 | trustworthiness（k=15） | seed 42との2D近傍の一致（k=10） |
| --- | --- | --- | --- | --- | --- |
| 42（採用） | 0.287 | 0.345 | 0.356 | 0.843 | 1.000 |
| 0 | 0.309 | 0.353 | 0.366 | 0.851 | 0.613 |
| 1 | 0.298 | 0.349 | 0.363 | 0.849 | 0.491 |
| 2 | 0.305 | 0.347 | 0.361 | 0.845 | 0.447 |
| 3 | 0.304 | 0.352 | 0.365 | 0.845 | 0.535 |

### パラメータを変えたとき（seed 42）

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

### 全体の形とplatformの偏り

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

## 初期Axes（事実）

案の3軸を、Mechanicsの配置とは独立に算出した。値ごとに、scope（第1段階の主要ルール）・根拠Pointer・null理由を`layouts.json`に保存した。算出は標準ライブラリ側の生成器（`axes_for`）で行う。

| 軸 | 算出 | 値の分布 | null |
| --- | --- | --- | --- |
| Signal variety | Input tokenのうち`signal=<category>`の種類数（明示claimの行のみ。同義キー・deviceの違いはまとめる） | 1: 266、2: 200、3: 47、4: 9、5: 1（BALLOON TARGET）。0（自動のみ）は無し | 0 |
| Automation | 機能的actionのうちautomatic=trueの割合 | 0: 221、0.5: 152、1/3: 83、2/3: 27、1/4: 23、その他11 | 0 |
| Role transformation types | 役変化tokenの種類数（不存在確認なら0） | 0: 356、1: 79、2: 67、4: 11、3〜8: 10 | 0 |

- 523件すべてで、既定の2軸（Signal variety × Automation）の値がそろった（`axes_available`）。
- 案の固定例（「Axesの値が未知ならnull」「自動行動ゼロの確認ならAutomationは0」）を検査に加えた。

### 点の重なり

値が少数の段階に集中するため、既定の2軸では523点が**26か所**にしか分かれない。

| 軸の組 | 異なる位置の数 | 最も多く重なる位置 |
| --- | --- | --- |
| Signal variety × Automation（既定） | 26 | (1, 0.5) に127点、(2, 0) に95点、(1, 0) に93点 |
| Signal variety × Role transformation types | 25 | (1, 0) に189点 |
| Automation × Role transformation types | 37 | (0, 0) に145点 |

解釈：どの組でも、少数の格子点に大量の点が積み重なる。案の「同点候補選択」「座標を保存したままの一時展開」は、補助ではなく、Axesの主な操作になる（問2）。

### 記録側の確認事項（Automationに影響）

入力mappingから呼ばれるのに`automatic=true`と記録されたactionが、9件（9 variant）ある。

- THUNDERのturn、HAVE IT COMINGのfire、CATE Pのturn、PIZZA ARROWのrelease、M JAMMINGのjam、STAR EATERのdrift、Wokのtilt-pan、SEA VS ISLANDのdig、TOSSED HUMANS SPLIT OVERのplace-wall。
- THUNDERは、tapと壁際の自動反転を1つのturnにまとめた結果、Automationが1.0になっている。データ仕様の分割基準（「automaticと直接入力で発動方式が異なる場合は別actionにする」）からは、分けるべき候補。
- ただし、入力で位置を決めて自動で動くなど、正しく記録されている場合もあり得る（未確定）（問3）。

## 試行1から持ち越した判断材料：後始末の断片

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

## 著者に判断を仰ぐ事項

1. **射影パラメータ**：案の試行値（n_neighbors=15、min_dist=0.1、seed 42）のままでよいか。局所の一致を優先するなら、n_neighbors=5またはmin_dist=0.0が上回る（k=3で0.414 / 0.328、現行0.287）。どれでも、2Dの隣り合いはseedで半分入れ替わる。→ **著者判断（2026-10-23）：n_neighbors=5、min_dist=0.1（案B）。**
2. **Axesの重なり**：既定の2軸では523点が26か所に重なる（最大127点）。ビューア実装で、次のどれを採るか。→ **著者判断（2026-10-23）：(a)と(b)の併用。** 表示時だけ同じ位置の点を並べて全点を見せ、点を選ぶと同じ位置の候補一覧を出す。
   - (a) 案どおり同点候補の一覧と一時展開で扱う
   - (b) 表示時だけ、同じ格子点の点を小さく広げて見せる（座標は保存しない）
   - (c) 既定の軸の組を変える（ただし、どの組でも重なりは大きい）
3. **automatic=trueかつ入力から呼ばれるaction 9件**：KB保守として原資料で確認し、必要なら入力発動と自動発動のactionに分けるか、このままにするか。→ **著者指示（2026-10-23）：確認。** 原資料で確認した結果は「9件の確認結果」の節。→ **著者判断（2026-10-23）：直す。** 分割基準に合わない4件を分割した（「判断の反映」）。
4. **platformの代理になるtoken**：メニューのpause（`time_manipulation=pause|menu`）は、ほぼWindows作品だけが持つ。近傍への影響は小さい（Windows作品の上位3近傍の95%は不変）。tokenに残すか、案の「メニュー操作は対象外」に合わせてusage=menuを距離から外すか。→ **著者判断（2026-10-23）：外す**（tokens-0.3）。
5. **後始末の断片**（試行1からの持ち越し）：現行（tokens-0.2）のまま進め、HOARD SPOUTのような記録の書き方（自機との接触をactor=nullとする）は、別途KB保守の候補とする、でよいか。→ **著者判断（2026-10-23）：現行のまま進め、記録の見直しは候補とする。** [BACKLOG](../BACKLOG.md)の「Verification and coverage」に登録した。

### 9件の確認結果（2026-10-23）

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

## 判断の反映（2026-10-23）

### 記録の補修（KB保守）
THUNDER・CATE P・PIZZA ARROW・M JAMMINGの正規調査JSONで、入力でも自動でも発動していたactionを分割した。

- 入力で発動する側は元のIDのまま`automatic=false`とし、条件を入力の部分に限った（mappingの参照はそのまま）。
- 自動で発動する側は新しいaction（`turn-at-edge`、`turn-at-wall`、`release-at-limit`、`jam-at-limit`、`automatic=true`）として加え、同じ効果を持たせた。
- 元のclaim（THUNDERの`c15`は「方向差で別actionに分割しない」という当時の判断を含んでいた）を入力側の事実に書き直し、自動側の根拠として新しいclaim `c-split-20261023`（明示、原資料の該当行）を加えた。
- 項目別チェックの`record_sha256`・functional_actionsのrecord_ids/claim_ids・確認理由を更新し、各作品のREADMEに補修の注記を入れた。メカニクス検査（524記録）は合格した。
- Automationは、THUNDERが1.0→2/3、CATE P・PIZZA ARROW・M JAMMINGが2/3→1/2になった。

### token定義（feature `tokens-0.3`）
usage=menuの時間操作（メニューの一時停止）からtokenを作らない。該当は28 variant（うちWindows作品22）。ルール上の一時停止（`pause|mechanic`）は残る。Windows作品の上位3近傍が同じplatformである割合は0.64→0.62になった。

### 射影（projection `umap-precomputed-0.2`）
n_neighbors=5、min_dist=0.1、random_state=42。523件すべてを射影し、警告は従来と同じ2つだけだった。

| seed | k=3 | k=10 | k=15 | trustworthiness（k=15） | seed 42との2D近傍の一致（k=10） |
| --- | --- | --- | --- | --- | --- |
| 42（採用） | 0.416 | 0.374 | 0.348 | 0.840 | 1.000 |
| 0 | 0.428 | 0.369 | 0.347 | 0.835 | 0.618 |
| 1 | 0.439 | 0.368 | 0.350 | 0.844 | 0.660 |
| 2 | 0.438 | 0.370 | 0.348 | 0.839 | 0.585 |
| 3 | 0.423 | 0.372 | 0.350 | 0.845 | 0.694 |

細い腕や本体から離れた小さな鎖ができ、2Dでほぼ重なる点は約3割に増える（判断前の比較）。案のとおり、これらの形を「ジャンル」や「未探索の領域」と読まない説明と、重なった点の一時展開がビューアで要る。

### Axesの表示（ビューア実装へ引き継ぐ）
既定の2軸は、補修後も26か所（最大128点）。同じ位置の点は、表示時だけ小さな円・格子に並べて全点を見せる。並べ方は表示専用で保存せず、値の差ではないことを凡例で示す。点を選ぶと、同じ位置の候補一覧を出す。

以上で試行2の確認事項はすべて決まった。次はビューア実装（[拡張案](atlas-extension-plan.md)の「既存星図との統合案」「UI状態と遷移」以降）。

## ファイル

- 射影・Axes：[scripts/build-atlas-layout.py](scripts/build-atlas-layout.py)（projection `umap-precomputed-0.1`）。Axesの定義と算出は[scripts/build-atlas.py](scripts/build-atlas.py)の`AXES`・`axes_for`。
- 検査：[tests/atlas-build.py](tests/atlas-build.py)。Axesの固定例（未知はnull、自動ゼロは0、不存在の確認は0、入力未確認はnull）、layoutsの構造（全variant、座標は有限、nullには理由、manifestのhash、mappedの一致）を追加した。
- 生成物：`data/atlas/layouts.json`（新規）。manifest.jsonの`projection`・`axes`・`counts.projected`、variants.jsonの`mapped`・`axes_available`を更新した。
