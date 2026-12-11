# 変更の記録

[README](../../README.md)にあった節を、ここへ移した。古い順に並ぶ。本文は日付を除いて元のままで、作品数・variant数などはその時点の値。以後の変更も、節として末尾に足す。設計上の判断は[DESIGN.md](../../DESIGN.md)、Atlasの試行と点検は[索引](README.md)から辿れる。

## カタログ追加

agentic-gamedev-gamesのREADME内9作品を著者指定で追加し、現在522作品・17分類です。ZIG SABER→BLINK SCOPEをone_button先頭、OVERTURN→HEAD RUSH→TWIN VECTOR→UNDERTOW→WRECKFALL→SKYHAUL→DRAFT LINEをbrowser先頭に追加しました。全9作品は2026年。DRAFT LINE・WRECKFALLはitch.ioへのdetailリンクです。画像色は435件で抽出、67件が有彩色少、20件が画像URL未設定。従来513行は履歴CSVに保存しています。

## カタログ追加と並びの修正

著者指定で5作品を正規CSVのbrowserへ追加し、現在527作品・17分類です（one_button 247、flash 114、browser 104）。PILEUP（agentic-gamedev-games、旧作のcrisp-game-lib PILEUPとは別行）とPARALLAXIAは、続く再取り込みで作者の上流CSVの位置になりました（下記）。VOLT KEEPER→COMET SLASH→CHAIN DRIFT（crisp-game-lib-12-games）はDRAFT LINEの直後に置きました。5作品の年は著者が2026年と確定しました。画像色は440件で抽出、67件が有彩色少、20件が画像URL未設定です。

同時に、生成のworks.jsonが正規CSVと食い違っていた点を解消しました。CSVはその生成の4分後にPAKU PAKU→ZIG SABER→BLINK SCOPEの順へ変わっていましたが、works.jsonは古い順のままでした（作品の内容は一致、ハッシュのみ不一致）。上の「カタログ追加」節の「one_button先頭」は当時の生成物についての記述です。

CHAIN DRIFT・COMET SLASH・VOLT KEEPERは調査済みのvariantがカタログ行と結び付き、Mechanics / Axesで年を持つようになりました。続けて、著者の指示（「a」）でPARALLAXIA・PILEUPの第1段階を調査し（[PARALLAXIA](../../games/mechanics/parallaxia/README.md)、[PILEUP](../../games/mechanics/pileup-getaway/README.md)）、Atlasを作り直しました。variantは524件になり、射影は全体を引き直しています。群は3段とも数（33・43・40）も構成も変わらず、新しい2作品はどの群にも入りません（最も近い作品との距離はPARALLAXIAが0.632、PILEUPが0.661）。群の名前はh0.60-21とh0.65-13で3つのtokenの1つが入れ替わり、確かな群の判定は変わっていません。既存522 variantの「似ている作品」上位3本も変わっていません。`tests/` の作品数を527、Mechanics一覧のvariant数を524に更新し、全検査がChromium（ヘッドレス、外部画像遮断）で通りました。PNGは更新していません。Flashの置き場の変更（`flash-browser/shared` → `games`）は星図から参照していないため、影響はありません。

## 上流CSVの再取り込み（Flashのリンク）

作者の上流CSV（games-web-pages）の2026-10-25の更新を取り込みました。Flash 114作品のリンクと画像は `https://abagames.sakura.ne.jp/flash/<slug>/` になり（slugは `flash-browser/games/` と一致）、111作品のリンク種別がdetailからplayになりました。そのためプレイ先の絞り込みは456件です。browserの並びも作者のものに合わせました。上流にない12-gamesの3作品は残しています。

作品IDは題名とリンクから作るので、Flash 114作品のIDが変わりました。色は新しい画像から取り直し、抽出449件、有彩色少75件、画像URL未設定3件です（URLがある524件はすべて取得・分析できました）。Atlasは作品IDの付け替えだけで、特徴・距離・近傍・群・射影座標は変わっていません。全検査がChromium（ヘッドレス、外部画像遮断）で通りました。

## Noiz2saのvariant統合

著者の判断で、難度だけが違うNoiz2saのendless 4 variantを1つに統合し、variantは521件になりました。射影は全体を引き直しています。群の数は3段とも変わりません（33・43・40）。h0.60のNoiz2saを含む群（A7Xpg・Labyracer・PARSEC47など、9→6）が確かな群になり、名前が表示されるようになりました。h0.65の群（17→13）からはNoiz2saの3点とBADDALIONが外れ、名前の3語が変わりました。`tests/mechanics.cjs` のvariant数を521に更新し、全検査が通りました。

## 回復の慣習の除外と「近い作品なし」

[token点検の追補](atlas-token-audits.md#atlas-token点検不適切な要素と自明な要素)の著者判断で、プレイヤーのミス・出現後の無敵の行（13 variant・26行）をAtlasのtokenから外しました（生成器0.8.0、feature `tokens-0.7`）。Titanionは記録を復帰の無敵とCLASSICの捕獲beamの無敵に分け、復帰の側だけを外しています。似ている作品3本が変わったのは521中24です。群は細かい段33（確か26）、中間43（13）、粗い段39（14）。

詳細の「Similar games」と地図の近傍の線は、距離が `close_limit` 未満の作品だけになり、1件もなければ「No close games」と表示します。`neighbors.json` は従来どおり3本を持ち、各本に `close` を付けます。しきい値は `scripts/build-atlas.py` の `CLOSE_LIMIT` で、著者の判断により0.6です。521中54（10%）が「No close games」になり、3本のうち1,309本が表示されます。`tests/close-neighbours.cjs` で両方の場合を確かめます。

PARALLAXIAとPILEUPの記録の分類を既存の記録に揃えたので（[PARALLAXIA](../../games/mechanics/parallaxia/README.md)）、PARALLAXIAの最近傍はPARSEC47（0.599）になりました。「No close games」は53件です。

## Axesビューの廃止

著者の判断で、Axesビューを外しました。AutomationとIsolationはColorに、Signal varietyはInputのDiscreteの分割（one kind / several kinds）に、Role swapsを含む全指標はMechanicsの一覧の並べ替え（Sort）に移しました。生成物は変えていません。分析と判断は[DESIGN.md](../../DESIGN.md#axesビューの廃止)にあります。`tests/mechanics.cjs` を新しい動作に合わせて更新し、全検査がChromium（ヘッドレス、外部画像遮断）で通りました。PNGは更新していません。

## 一覧の統合

著者の判断で、Map / Listの切り替えをなくし、一覧をSearchの欄に統合しました。検索語が空なら現在のビューの作品をすべて並べ（以前の60件の上限はなくした）、MechanicsではSortで並べ替えます。一覧はビューの切り替えに追従し、詳細を閉じると選んだ行へ戻ります。`L`キーと画像を並べた表示（グリッド）はなくなりました。経緯は[DESIGN.md](../../DESIGN.md#一覧の検索欄への統合)。検査を新しい動作に合わせて更新し、全検査がChromium（ヘッドレス、外部画像遮断）で通りました。PNGは更新していません（`mobile-list.png`は以前の一覧の画像のまま）。

## Group色の廃止

著者の判断で、ColorのGroupを外しました。粗い段の確かな群は14で143 variant（27%）しか含まず、色にすると大半が灰色になるためです。群は地図の影・名前・群のカード・詳細の「Groups」で引き続き示します。経緯は[DESIGN.md](../../DESIGN.md#group色の廃止)。全検査が通りました。

## None色の廃止

著者の判断で、ColorのNone（全点を同じ中立色で塗る）を外しました。検索の絞り込み・規則の骨格の強調・選択は、点の色に関係なく薄さと輪で示すため、中立色の役割がほとんどありませんでした。経緯は[DESIGN.md](../../DESIGN.md#none色の廃止)。全検査が通りました。

## 画像の色枠

著者の判断で、拡大して点が作品画像に替わったとき、画像の外周に現在の色（Year・Platform・Input・Automation・Isolation）の1pxの四角い枠を描くようにしました。Imageでは枠を付けません（色が画像そのものに由来するため）。経緯は[DESIGN.md](../../DESIGN.md#画像の色枠)。`tests/mechanics.cjs` で枠が色に従うこととImageで枠がないことを画素で確かめ、全検査が通りました。この環境では外部画像の取得が遮断されていたため、実際の画像の上での見え方は確認していません。

## 接触の主体の記入

HOARD SPOUTとTURTLE TIDEの記録で、actor・targetがnullだった接触の行を原資料で確かめて記入したので（[第1段階調査記録](../../games/mechanics-stage1.md)の該当する段落）、Atlasの生成物を作り直しました。HOARD SPOUTの近傍からPHASERUNが外れました（[試行2](atlas-plan-and-trials.md#atlas-試行2の報告射影とaxes)で指摘された問題）。近傍が変わったのはHOARD SPOUT・PHASERUN・MISSILE GUIDEの3作品で、ほかは距離だけが変わりました。生成器とtokenの定義は変えていません。

## 定期的な加点の分離

著者の判断で、記録の語彙0.4にtriggerの`periodic`（毎updateや一定の間隔の到来による加点）が加わり、得点の`timeout` 70行のうち46行が`periodic`へ移りました（[第1段階調査記録](../../games/mechanics-stage1.md)の該当する段落）。Atlasの生成物を作り直し、似ている作品3本が変わったのは521中26です。`mechanics.js`は`periodic`を「Scores over time or distance (periodic)」、残る`timeout`を「Scores when a timer fires (timeout)」と表示します。生成器は変えていません。ブラウザ試験のPAKU PAKUのグループの確認は、固定の「6 games」をやめて`clusters.json`から期待値を作る形にしました（PAKU PAKUの群は今回不安定になり、表示されません）。

## 敵の出現の猶予

著者の判断で、Labyracerの敵の出現後の猶予（記録で分けた2行）を、自機の無敵と同じ慣習としてtokenから外しました（`ENEMY_SPAWN_GRACE`、tokenの集合は変わらないのでfeatureの版は`tokens-0.7`のまま）。続けてTYPINGCOMMANDの時間の行の分類を直したので、Atlasの生成物を作り直しました。

## 難度変化の付け替え

難度変化でtargetがpositionだった行のうち69行を、移動量を表すspeedの算出状態へ付け替えた（[第1段階調査記録](../../games/mechanics-stage1.md)の該当する段落）ので、Atlasを作り直しました。似ている作品3本が変わったのは521中64です。ブラウザ試験の入れ子の群の確認は、固定のSUB JUMP（小さい群が不安定になった）をやめ、`clusters.json`から2つの表示される群を持つ作品を選ぶ形にしました。

## durationの整理

記録の`duration`のうち処理順の27行を`sequence`、周期の4行を`frequency`へ移した（[第1段階調査記録](../../games/mechanics-stage1.md)の該当する段落）ので、Atlasの生成物を作り直しました。ブラウザ試験の「どの群にも入らない作品」と「入れ子の群」の確認は、固定の作品名（GRAVITY BOMB・SUB JUMP）をやめて`clusters.json`から選ぶ形にしました。

## 残り距離のdistance

語彙0.5でstateの分類に`distance`（次の出現までなどの残り距離、74件）を加えた（[第1段階調査記録](../../games/mechanics-stage1.md)の該当する段落）ので、Atlasを作り直しました。似ている作品3本が変わったのは、durationの整理と合わせて521中110です。`mechanics.js`は残り距離を「Tracks a distance to the next event」、その難度変化を「Distances to the next event get shorter over play」と表示します。確かな群のうち名前に使うtokenがない群（粗い段の68作品）が初めて現れたので、地図には名前を出さず、カードと一覧では「A group with no distinctive rules」と示します（[DESIGN.md](../../DESIGN.md)）。

## 残り距離の追加

記録で、原資料を読み直した残り距離9件を`distance`へ移した（[第1段階調査記録](../../games/mechanics-stage1.md)の該当する段落）ので、Atlasの生成物を作り直しました。生成器・表示は変えていません。

## nullの相互作用

actor・targetがともにnullの相互作用のうち、効果がentity 1つだけに作用する25行のtargetを埋めた（[第1段階調査記録](../../games/mechanics-stage1.md)の該当する段落）ので、Atlasの生成物を作り直しました。生成器・表示は変えていません。

## きっかけを持たない継続処理（tokens-0.8）

記録で、得点以外の毎updateの継続処理251行のtriggerをnull（きっかけなし）にした（[第1段階調査記録](../../games/mechanics-stage1.md)の該当する段落）。生成器はnullのtriggerからきっかけのtoken（`trigger_op`）を作らない（生成器、feature `tokens-0.8`、`mechanics.js`の対応版も更新）。「A timer (timeout) causes movement」を持つ作品は36%から17%になり、似ている作品3本が変わったのは521中71です。

## よくあるtokenの整理（tokens-0.9）と閾値の決め直し

著者の判断で、4割以上のvariantが持つtoken 32個を整理した（記録は変えない）。共通のtokenは似ている根拠にならないためである。

- **既定値を削る（8個）**：リアルタイム、入力と無関係に時間が進む、2D、端あり、連続空間、終わりなし、固定カメラ、スクロールなし。少数派の値（ターン制、3D・1D、端なし・wrap、grid、stages等）は別のtokenとして残る。1つのvariantが複数の値を持つ場合も、削るのは多数派の値だけ。
- **反対側に置き換える（3個）**：得点を持つ→「Tracks no score」、移動する→「Has no move action」、押し続けて操作→「No input acts while held」。不在のtokenは、その欄（state一覧・行動一覧・入力）全体の根拠claimに基づく。
- **削る（14個）**：stateを持つか（位置・難度・速さ・時間・モード・倍率・配置・向き）、大まかなきっかけ（接触→状態変化・接触→破壊・閾値→状態変化・接触→得点・閾値→破壊）、時間で難度が上がる。
- **残す（7個）**：ほぼ半々で反対側が自然に決まらないもの（押す、保持、一瞬の入力、接触で終了、自動で動く、倍率）と、反対側が複数ある「ミスしても続く」。

作品どうしの距離が全体に大きくなった（中央値0.77→0.91）ので、著者の判断で閾値を新しい分布から決め直した。群を切る高さは0.50・0.60・0.65から0.64・0.73・0.76へ（各段で群に入るvariantが変更前とほぼ同じ153・326・380）、`close_limit`は0.6から0.7へ（近い作品なしが51、変更前56）。似ている作品3本が変わったのは521中477（重なりの平均0.58）。規則の量と孤立度の相関（rho）は0.02から0.19に上がった。ブラウザ試験の粗い段のIDは、固定の`h0.65`をやめて`clusters.json`から取る。

## 操作の目的と著者のタグ（tokens-1.0）

[見落としの点検](atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし)の著者判断で、記録の語彙0.6に操作の目的`purpose`とゲーム単位の`mechanic_tags`を加え、全521記録に付けた。語彙は著者の2023年のメカニクスタグ（[写し](../../sources/mechanic-tags-2023.md)）による。生成器0.9.0・feature `tokens-1.0`で、カテゴリPurpose（重み1.5）とMechanic tags（重み0.5）を加えた。Mechanic tagsは、両方の作品がタグを持つときだけ比べ、調査者の判断（推定）のタグもtokenにする。ビューアは2つのカテゴリと新しいtokenの表記（「Hold to extend (purpose)」「Mechanic tag “player: string”」など）に対応した。似ている作品3本が変わったのは521中402（重なりの平均0.61）、近い作品なしは56（変更前51）。`close_limit`と群を切る高さは変えていない。

続けて、著者の判断で、場（field）の空間・形の16タグもMechanic tagsに入れた（題材の3タグは入れない）。著者のタグを81記録に101件写し、タグのない作品に調査者の判断で163記録に199件付けた。重みは0.5のままとした（試算では、上げても伸縮の作品のまとまりは良くならず、近傍の入れ替わりが増えるだけだった）。場のタグを加える前と比べ、似ている作品3本が変わったのは521中113（重なりの平均0.92）、近い作品なしは62（加える前56）。

続けて、著者の判断で、操作の分類を言い直すだけの目的（移動の操作の目的がmove、など）には「入力→目的」のtokenを出さないことにした（生成器0.9.1、feature `tokens-1.1`）。Inputの「入力→操作」と同じことを二重に数えていたためである。`purpose=…`のtokenは残す。Purposeの重みは1.5のまま。整理の前と比べて似ている作品3本が変わったのは521中183（重なりの平均0.86）、近い作品なしは58。経過は[見落としの点検](atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし)の「意味の重なるtokenの整理」。

さらに、著者の判断で、押すキーの選び方そのものが操作の内容になる入力（キーの配置が画面の位置に対応する、文字や数字を打つ）を、記録の信号の`key_range: whole_keyboard`で表した（6作品）。生成器0.9.2・feature `tokens-1.2`で、Inputのtoken `key_range=whole_keyboard`になる。似ている作品3本が変わったのは521中5。

続けて、著者の判断で、記録の操作の分類transformとmanipulateの境目を定め（体の形を変えるか、それ以外の状態を変えるか）、22の操作を振り分け直した。SIN CARの操作に目的extendも付けた。生成器とfeatureの版は変えていない。似ている作品3本が変わったのは521中40。SINE CIRCUSとSIN CAR（0.880→0.762）、TAPE JとBOX SNAKEが互いの近傍に入った。経過は[見落としの点検](atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし)。

続けて、著者の判断でBallBlastの記録にタグ2つを足し、輪を自機から外した。似ている作品3本が変わったのはBallBlastだけで、B BLASTが1位（0.778→0.752）になった。経過は[見落としの点検](atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし)。

続けて、著者の判断でBOXINBOXにタグ3つを足した。似ている作品3本が変わったのはBOXINBOXだけ（3位がWALLALLからSKI GAMEへ）。Noizとの近さ（0.509）は変わらない。経過は[見落としの点検](atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし)。

続けて、著者の判断でFROM FOUR SIDESにタグを足し、FROM TWO SIDESの記録の書き方を揃えた。2作は0.640から0.408になり、互いの1位になった。似ている作品3本が変わったのは521中10。経過は[見落としの点検](atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし)。

続けて、近さの点検の試行で出た3件を原資料で確かめ、Noiz2の2記録の星の仕組みの書き方をNoiz2saに揃え、WIPE BLADEの目的にreverse_stateを加えた（RPSは著者のタグどおりで変えない）。Noiz2—Noiz2saは0.742から0.613、WIPE BLADEの1位はWIPER（0.672）になった。似ている作品3本が変わったのは521中7。経過は[見落としの点検](atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし)。

## 作品の追加と台帳の同期

カタログに作品を足すたびに手で直していた台帳を、`scripts/sync-ledgers.py` がそろえるようにした。`update.py` は、データを作る前にこれを呼ぶ。

- **カタログに加わった作品**：年代台帳に年が未確認の行（`certainty=unknown`、年は著者が決める）を、対象台帳に未着手（`not_started`）の候補と追加の履歴を足す。配置CSV、台帳の「data row」の行番号、`seed_files` のハッシュを更新する。
- **カタログから消えた作品、題名・リンクが変わった作品**：「decide:」として報告するだけで、台帳は書き換えない。
- **変わった記録**：照合値（`record_sha256`、slotの `record_ids`）は、`--reviewed` で読み直したと示した記録だけを更新する。それ以外は報告する。`check-stage1-research.py` は、`record_ids` と記録の項目の食い違いも検出するようになった（これまではAtlasがそのvariantを黙って落としていた）。

ブラウザテストの件数（作品数、カテゴリ数、`play` の数、variant数）は、`tests/expected.cjs` がデータから読む。年が未確認の作品と、Atlasを作った後に加わった作品も、テストで扱えるようにした。

作業用のコピーで、カタログに1行足して `update.py` を実行した。年代台帳・対象台帳・配置CSVの差分はそれぞれ追加の行だけで、検査と全ブラウザテストが通った。台帳の同期は `tests/ledger-sync.py` で確かめる（追加、削除の報告、記録の変更の報告と更新）。

## SWATHの追加

著者の指示（「まず csv ファイルの browser ゲームの先頭に以下のゲームSWATHの情報1行を追加できるか」「上記方針で良い。進めよ」）で、agentic-gamedev-gamesの見下ろし型アリーナシューティングSWATHをカタログのbrowserの先頭に加え、Mechanicsにも載せた。カタログのスナップショット日は2026-12-11。

- **年代**：SWATHを加えたコミット（4e3d646）の年から、公開年を2026年と推した（`inferred`）。著者は公開年を個別に述べていない。
- **記録**：固定commit 48d3526の`docs/swath/core.js`と`main.js`の入力接続を読み、[記録](../../games/mechanics/swath/README.md)（`swath` / `web-1f7ff56b-standard`）を書いた。主要15項目を原資料との第二読で確認した。42の船、level 0〜5、clear後の継続は同じルールの設定として1つのvariantにした。調査者の判断で、著者のタグ`weapon:auto aiming`を付けた（推定）。
- **Atlasの変化**：522 variant・512作品。群の数と構成（h0.64は41、h0.73は54、h0.76は54）、確かな群の名前は変わらず、SWATHはどの群にも入らない。似ている作品3本が変わったのは521中1（PARALLAXIAの3位にSWATHが入った）。SWATHから最も近いのはBLASNAKE（0.723）、次にPARALLAXIA（0.724）で、近い作品の閾値0.7より遠いので「近い作品なし」になる。
- **テスト**：検査、Python 3本、ブラウザ10本が通った。

著者の判断（「2026で良い。同じで良い。auto aiming で良い」）で、公開年を2026年と確定し、年代台帳に`author_reported`の行を足した（推定の行は根拠の履歴として残す）。船・level・継続を1つのvariantにまとめること、`weapon:auto aiming`のタグも、そのままとした。

## EMBER HAWKの追加

著者の指示（「次に以下を同様に追加」）で、agentic-gamedev-gamesのボクセル縦スクロールシューティングEMBER HAWKを、SWATHと同じ手順で加えた。カタログではbrowserの先頭（SWATHの前）に置き、Mechanicsにも載せた。カタログのスナップショット日は2026-12-11。

- **年代**：EMBER HAWKを加えたコミット（c4c9e96）の年から、公開年を2026年と推した（`inferred`）。著者は公開年を個別に述べていない。
- **記録**：固定commit 48d3526の`docs/ember-hawk/main.js`（rulesの主要関数）と`levels.js`（7面の値）を読み、[記録](../../games/mechanics/ember-hawk/README.md)（`ember-hawk` / `web-de9a338c-standard`）を書いた。主要15項目を原資料との第二読で確認した。3つの船と、通常の順・REVERSEは、同じルールの設定として1つのvariantにした（調査者の案）。ショットは決まった扇で狙わないので、`weapon:auto aiming`のタグは付けていない。
- **Atlasの変化**：523 variant・513作品。群の数と構成（h0.64は41、h0.73は54、h0.76は54）と確かさは変わらず、EMBER HAWKはどの群にも入らない。確かな群の名前は1つ変わった：h0.64のI'M FRONTLINE・DEADLY BALLS BOUNCE・pongpectorの群で、3つ目の語が`timing=frequency`から`score_modifier=risk`になった。似ている作品3本が変わったのは522中1（SWATHの1位にEMBER HAWKが入った）。EMBER HAWKから最も近いのはComraid（0.624）、次にBlasnake（0.638）、Noiz2sa（0.656）で、3本とも近い作品の閾値0.7より近い。
- **テスト**：検査、Python 3本、ブラウザ10本が通った。

著者の判断（「1. ok 2. ok 3. タグ無しで良い」）で、公開年を2026年と確定し、年代台帳に`author_reported`の行を足した（推定の行は根拠の履歴として残す）。3つの船と通常の順・REVERSEを1つのvariantにまとめること、著者のタグを付けないことも、そのままとした。

## DAWN LINEの追加

著者の指示（「同様に以下を追加」）で、agentic-gamedev-gamesの夜の反重力レースDAWN LINEを、SWATH・EMBER HAWKと同じ手順で加えた。カタログではbrowserの先頭（EMBER HAWKの前）に置き、Mechanicsにも載せた。カタログのスナップショット日は2026-12-11。

- **年代**：DAWN LINEを加えたコミット（9f42d5c）の年から、公開年を2026年と推した（`inferred`）。著者は公開年を個別に述べていない。
- **記録**：固定commit 48d3526の`docs/dawn-line/sim.js`（rulesの全体）と`game.js`の入力接続を読み、[記録](../../games/mechanics/dawn-line/README.md)（`dawn-line` / `web-7d582986-standard`）を書いた。主要15項目を原資料との第二読で確認した。役割の変化はない（`known_absent`）。3つのコースは同じルールの設定として1つのvariantにした（調査者の案）。著者のタグは付けていない。
- **Atlasの変化**：524 variant・514作品。群の数と構成（h0.64は41、h0.73は54、h0.76は54）、確かさ、確かな群の名前は変わらず、DAWN LINEはどの群にも入らない。似ている作品3本が変わった作品はない（523中0）。DAWN LINEから最も近いのはDRAFT LINE（0.782）、次にCAR GATE（0.812）、Urban Drivin'（0.812）で、近い作品の閾値0.7より遠いので「近い作品なし」になる。
- **テスト**：検査、Python 3本、ブラウザ10本が通った。

著者の判断（「1. ok 2. ok 3. field:3d」）で、公開年を2026年と確定し、年代台帳に`author_reported`の行を足した（推定の行は根拠の履歴として残す）。3つのコースを1つのvariantにまとめることもそのままとし、著者のタグ`field:3D`を付けた（調査者が示した候補から著者が選んだ）。タグを足してAtlasを作り直すと、群の数と構成、確かさ、確かな群の名前は変わらず、似ている作品3本が変わったのは524中2（DAWN LINE自身と、DRAFT LINEの3位にDAWN LINEが入った）。DAWN LINEから最も近いのはDRAFT LINE（0.767）、次にGearToyGear（0.777）、Urban Drivin'（0.797）で、どれも閾値0.7より遠い。検査とブラウザ10本が通った。
