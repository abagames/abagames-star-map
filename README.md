# ABA Games 作品星図

ABA Gamesの作品を星図として並べる、英語UIの静的Webアプリ。

2026-12-11に著者のナレッジベース（KB）の `work-star-map/` から独立させました（KB `main` の be47ee6 時点）。同日以降、このリポジトリが星図の入力（作品カタログ `sources/abagames_games.csv`、年代台帳 `games/chronology.csv`、メカニクス調査記録 `games/mechanics/`）の正本です。KB側の同じファイルは分離時点の記録として残り、更新されません。作品の追加などエージェントが作業するときの手順は [AGENTS.md](AGENTS.md) にあります。

以下の節のうち日付の付いたものは、KB内にあった時期の記録です。当時のパス `work-star-map/X` は、このリポジトリの `X` に当たります。KBにだけあるページへのリンク（BACKLOG.md、archive/ など）は、分離時点の参照として残しています。

## 起動

リポジトリルートで実行します。Nodeの依存パッケージは不要です。

```sh
python3 scripts/build-data.py --snapshot 2026-11-05
python3 -m http.server 8765 --bind 127.0.0.1
```

ブラウザで `http://127.0.0.1:8765/` を開きます。

分類名を選択して拡大、ドラッグして移動、ホイール・ピンチ・＋−で拡大縮小します。作品選択で詳細が開きます。ヘッダーの Search は作品の一覧を兼ね、検索語が空なら現在のビューの全作品を並べます。題名・プレイ先リンクで絞り込めます。キーボードでは分類ボタンと Search の一覧からアクセスします。全体ボタンで元の地図に戻ります。

ヘッダーの Categories / Timeline / Mechanics でビューを選びます（C・T・M）。3つは並んだ同格のボタンで、選択中のビューのボタンが押された状態になります。Categories は、以前の Star（カタログ分類ごとの星群）です。Categories / Timeline と Mechanics の間で切り替えると、カタログ項目の点が対応する調査variantの位置へ動きます（複数variantなら分かれ、対応がなければ薄れて消えるか現れます）。Mechanics は、第1段階の主要ルールを調査した521 variantを点にした図です。詳細には似ている作品（元の距離による最大3本と共有する規則の骨格）、比較、規則の構造を表示します。色はフッターの Color で Image / Year / Platform / Input / Automation / Isolation を選べ、選んだ色は全ビュー共通です（作品はビューを替えても同じ色のまま）。Mechanicsでは、Search の一覧を Sort で各指標（Signal variety・Automation・Role swaps・Year・Isolation）の大きい順に並べ替えられます。Axesビューは2026-11-05に廃止しました（[DESIGN.md](DESIGN.md#axesビューの廃止--2026-11-05)）。

## 構成

- [DESIGN.md](DESIGN.md)：設計判断、参考資料、未検証事項。
- [atlas-extension-plan.md](atlas-extension-plan.md)：Mechanics / Axesビューの拡張案（冒頭に作業の経過）。データ要件、距離、射影、比較UI、未調査・根拠の扱い。試行1〜3とビューアの初版・第2版（2026-10-23）を終えた。
- [atlas-trial-1.md](atlas-trial-1.md)：Atlas試行1（特徴・距離・近傍のオフライン生成）の報告と著者への確認事項（2026-10-22）。
- [atlas-trial-2.md](atlas-trial-2.md)：Atlas試行2（UMAP射影と初期Axes）の報告と著者への確認事項（2026-10-22）。
- [atlas-trial-3.md](atlas-trial-3.md)：Atlas試行3（元の距離による群・群の名前・規則の量×孤立度）の報告と著者判断の反映（2026-10-23）。
- [atlas-token-audit.md](atlas-token-audit.md)：Atlasのtokenの点検（不適切な要素・自明な要素）と著者への確認事項（2026-10-23）。2026-11-05に回復・やり直しの慣習（ミスの後の無敵など）の追補と判断事項3つを加えた。
- [atlas-omission-audit.md](atlas-omission-audit.md)：Atlasのtokenの見落としの点検（2026-11-06）。著者のメカニクスタグ（2023年）を基準に、72タグ中38タグをtokenが表せていないことと、操作の分類の揺れを報告し、判断事項4つを示した。
- `scripts/build-atlas.py`、`scripts/build-atlas-layout.py`、`scripts/build-atlas-clusters.py`、`scripts/analyze-atlas.py`、`scripts/audit-omissions.py`（見落としの点検。著者のタグのリポジトリを手元に取得して実行）、`scripts/audit-pair-candidates.py`（近さを点検する組の候補）、`tests/atlas-build.py`、`data/atlas/`：Mechanics / Axesの生成器（射影は`uv`で版を固定して実行）・集計・検査・生成物。
- `index.html`、`style.css`、`app.js`、`mechanics.js`：依存のないブラウザ実装。`mechanics.js` はMechanicsデータの読込と検証、色、tokenの表記。
- `scripts/build-data.py`：元CSVを読み、安定したIDとソースハッシュを付けてJSONを生成。
- `data/works.json`：2026-08-15の原カタログに、2026-10-06の指定9作品と2026-11-05の指定5作品を追加した527行。元の文字列とURLを保持。
- `tests/browser.cjs` ほか：Playwrightによる操作・データ・表示確認。`tests/mechanics.cjs` はMechanics（色・一覧の並べ替えを含む）。

## 範囲

遠景は星群、拡大時は作品画像を表示します。星の色は作品画像の特徴色です（白：有彩色が少ない、灰：未取得）。星の大小は人気や重要性を表しません。Starの初期全景では小分類を含む全17カテゴリ名を表示します。ラベルは星群の上端の近くに置き、重なる場合だけ近傍へ調整して線で対応を示します。Timelineの小分類名は拡大時に現れます。

527件はゲームとツールを含むカタログ収録数であり、生涯作品数ではありません。著者指定のagentic-gamedev-gamesの9作品（2026-10-06）と5作品（2026-11-05）を追加済みです。公開先が `undefined` の5件も残し、リンクボタンを表示しません。画像未設定・取得失敗はタイトルで代替します。

画像は元サイトから取得します。ネットワーク状況や外部サイトの状態で表示できない場合があります。画像のローカル保存はしていません。`play` はCSVのリンク分類であり、現行ブラウザで遊べることの保証ではありません。KB記録はローカルサーバーのMarkdownへのリンクです。公開版ではその閲覧方法を別途整備します。

## 検証

Playwrightが使える環境で `node tests/browser.cjs` を実行します。別の場所に導入済みの場合は、`STAR_MAP_PLAYWRIGHT` にそのモジュールへのパスを指定します。HTTPサーバーを先に起動してください。

2026-10-23のChromium（ヘッドレス）で、既存7検査に加えて `tests/mechanics.cjs` を確認した。対象は、初回だけのデータ読込とハッシュ照合、選択を保ったビュー切替（基準点の画面位置が1px以内）、似ている作品3本と比較・Escapeでの復帰、複数variantの選択、対象外作品の説明と位置を作らないこと、色のビュー別記憶、重なった点の候補一覧、Axesの値と並べ方・軸の変更、モーション低減、一覧のキーボード操作、variantへの直接リンク、390px・320pxのヘッダー、ハッシュ不一致時の拒否。第2版で加えた群（縮尺による段、確かな群だけの名前、群のカード、直接リンク）、寄与バー、共有点を光らせる件数、Group色、Rule count・Isolationの目盛りと注記、`timeout`の表記も確認した。同環境の連続パンのフレーム間隔p95は約17ms、点の選択から詳細表示までp95は約30ms（Star・Mechanics・Axes）。この環境では外部画像の取得が遮断されていたため、`tests/` の既存PNGは更新していない（`mechanics.png` は画像なしの状態）。実機・人間による探索評価は未実施。

2026-10-06のChromiumで522件・17分類、検索、作品選択、個別URLからの復元、340件への絞り込み、公開先未設定、一覧、390px幅の詳細表示、未捕捉例外なしを確認。全景・PC・モバイルのPNGは `tests/` に保存。外部画像は一部の取得を確認し、全画像の可用性は検証していません。実機での操作感・人間による探索評価は未実施です。

## Mechanics / Axesのデータ生成

正規調査JSONと項目別チェックから、`data/atlas/` の7ファイルを作ります。ブラウザは生成済みのファイルを読むだけで、距離や射影を計算しません。

```sh
python3 scripts/build-atlas.py        # 特徴・距離・近傍（標準ライブラリ）。古いlayouts.jsonは消す
UV_CACHE_DIR=<書き込める場所> uv run --no-project --python 3.12 \
  --with umap-learn==0.5.7 --with numpy==2.0.2 --with scipy==1.14.1 --with scikit-learn==1.5.2 \
  --with numba==0.60.0 --with llvmlite==0.43.0 --with pynndescent==0.5.13 \
  --with joblib==1.4.2 --with threadpoolctl==3.5.0 --with tqdm==4.66.5 \
  python scripts/build-atlas-layout.py # 射影とAxes。古いclusters.jsonは消す
python3 scripts/build-atlas-clusters.py # 群と試行中の軸（標準ライブラリ、試行3）
python3 tests/atlas-build.py
```

projectのPythonへパッケージを入れず、`uv` で版を固定して実行します。ブラウザは `manifest.json` の版と各ファイルのSHA-256を照合し、一致しない場合はMechanics / Axesを表示せず理由を出します（Star / Timelineはそのまま使えます）。ハッシュの照合には `crypto.subtle` が要るため、`127.0.0.1` などの安全な文脈で開きます。調査記録・チェック記録・カタログ（`data/works.json`）を更新したら、3つとも順に再実行します。

## 色データの生成

HTTPサーバーとPlaywrightを使います。ネットワーク接続が必要です。

```sh
node scripts/build-colors.cjs
```

`STAR_MAP_PLAYWRIGHT` で導入済みモジュールの場所を指定できます。画像は `/tmp/aba-star-map-image-cache`（環境変数 `STAR_MAP_IMAGE_CACHE` で変更可。`/tmp` 直下に書けないサンドボックスでは `$TMPDIR` 配下を指定）に一時保存し、色と出典情報を `data/colors.json` に書きます。保存済みの色結果は再利用します。取得失敗した画像を再試行する場合は `--retry-unavailable` を付けます。元CSVや作品の位置は変更しません。色JSONのカタログハッシュが一致しない場合は、誤った色を流用せず灰で表示します。

色生成結果：426件で特徴色を抽出、67件は有彩色が少ない画像、20件は元CSVで画像URL未設定。URLがある493件はすべて取得・分析できました。元画像URLを保存し、取得時のみ末尾の空白を除去します。画像の内容は取得時点のもので、2026-08-15当時の画像を復元したものではありません。

## キーボード操作

`+` / `=`：拡大、`-`：縮小、矢印：地図を移動、Shift＋矢印：大きく移動、`0` / Home：全体表示、`/` / `F`：検索・一覧、`C`：Categories、`T`：Timeline、`M`：Mechanics（選択中のビューのキーを押しても変わらない）、`?`：説明、Escape：重なった点の候補・比較・検索・詳細を順に閉じる。検索欄などへの入力中、IME変換中、説明ダイアログ内では地図ショートカットを発動しない。Ctrl・Command・Altを伴うブラウザ操作を維持する。一覧では拡大・縮小・地図移動を発動しない。

## CSV更新後のワークフロー

1. 正規の `sources/abagames_games.csv` を更新します。
2. CSVの収集日を指定して、次を実行します。

```sh
python3 scripts/update.py --snapshot YYYY-MM-DD
```

更新処理は、一時HTTPサーバーの起動 → CSVからデータ生成 → 代表色の更新 → ID・URL・ハッシュの照合 → JavaScript構文確認までを行います。既存の閲覧サーバーとポートは競合しません。終了後に星図を再読み込みしてください。失敗時は生成JSONを更新前へ戻します。同時更新は拒否します。

色生成にはcurl・Node・PlaywrightとChromiumが必要です。この環境では、導入済みPlaywrightを指定して実行できます。

```sh
STAR_MAP_PLAYWRIGHT=/home/cs8k/github/agentic-gamedev-games/node_modules/playwright \
  python3 scripts/update.py --snapshot YYYY-MM-DD
```

収集日は実行日・公開日ではなく、そのCSVを取得した日を指定します。作品数、分類数、Helpの件数、画面の収録日はデータから更新されます。新分類は既存星群の外側へ自動配置します。追加・削除で分類内の配置は変わる場合があります。

同じIDと画像URLの色は再利用し、削除された項目の色は取り除きます。画像URLを変えずに画像の内容だけ更新した場合は `--refresh-colors` を指定すると全画像を再取得・分析します。失敗した色だけ再試行する場合は `--retry-unavailable` を指定します。画像取得の失敗は灰色として記録し、CSVの形式エラーやブラウザ起動失敗とは区別します。

この処理は星図の派生データを更新します。公開先への配信は別の作業です（KBの `games/catalog.md` など、KB側のページはもう更新しません）。

## 年代を横軸にしたTimeline

ヘッダーの「Timeline」またはTキーで切り替えます。横軸は年代、縦方向は元カタログのカテゴリ。星の色・作品選択・検索・絞り込み・拡大縮小は共通です。同年・同カテゴリの作品は年の帯内で3列に並べ、列の位置に月日や順序の意味はありません。年の範囲がある資料は開始年へ置き、詳細に範囲を表示します。

527作品すべての配置年をgames/chronology.csvから取り込みます。公開年代候補382、改訂版17、仮配置128を含み、全作品の初公開年が確定したという意味ではありません。詳細に年・範囲と英語の推定注記を表示します。

年代台帳の更新後は `python3 scripts/build-data.py --snapshot 2026-11-05` で年代を再取り込みできます。このsnapshotは現在のカタログ更新日（2026-11-05）です。原513行の収集日は2026-08-15です。通常のupdate.pyにも同じ取り込み処理が含まれます。配置の優先順位・矛盾検出は配置エクスポーター（`scripts/export-game-chronology-placement.py`、KBから移した）を再利用し、正規CSVを変更しません。新規作品の年が未登録ならUnknownの帯へ置きます。

`tests/side-view.cjs`で527件の年代・年順・星間隔・切り替え時の位置復元・注記・一覧・モバイル・Helpの収まりを検証します。外部画像へのアクセスを遮断したテストです。スクリーンショットはtests/side-overview.pngとtests/side-mobile.png。

## 星図とTimelineの切り替え

切り替えは約720msで星の座標が変わります。倍率を変えず、選択中の星（未選択なら絞り込みに合う画面中央近くの星）を同じ画面位置に保ちます。全景を見たいときはAll / 0 / Homeを使ってください。移動中のパン・ズームは継続でき、再切り替えは現在の位置から反転します。OSのモーション低減設定ではアニメーションを省略します。

全ての星を同時に同じ画面位置に保つことは異なる配置間ではできないため、注目する星を基準に周囲が並び替わる設計です。切り替えで全体表示に戻さず、検索条件と選択状態を維持します。

Timelineのカテゴリ名は、カテゴリ内の全作品の星中心の平均Yへ合わせ、左端に固定します。検索・絞り込みで基準位置は変えません。重なるラベルだけ画面上でずらし、細い線で本来の高さとの対応を示します。星の位置・倍率を維持する切り替えは継続し、ラベルも滑らかに移動します。

Timelineのカテゴリ帯は、Starでの各カテゴリの全作品の星中心の平均Yを基準に、上から順に並べます。切り替え時の上下関係を揃え、検索・絞り込みで順序は変えません。帯の高さは引き続き作品の混雑に合わせます。

## 作品の拡大と探索位置への復帰

作品を選ぶと約520msで拡大・移動し、詳細を表示します。拡大率は最低3倍、すでにそれ以上なら現在の倍率を維持します。詳細を閉じると、最初に作品を選んだときの倍率・位置へ滑らかに戻ります。詳細を開いたまま別作品を選んでも戻り先は上書きしません。

詳細表示中にStar map / Timelineを切り替えた場合は、現在のビューを維持し、選択前の画面中央に近い星を基準に元の探索位置を対応させます。Search の一覧から選んだ場合は、一覧とスクロール位置・選んだ行へ戻ります。モバイルでは星を画面上側へ置き、詳細に隠れにくくします。モーション低減設定では即時に切り替わり、手動のパン・ズームはカメラ移動を中断して操作を引き継ぎます。

`tests/focus-return.cjs`で拡大・復帰、連続選択、投影切り替え後の復帰、Escape、モーション低減、一覧スクロール、モバイルの星と詳細の位置関係を検証します。

星にホバーするとフッター左側に作品名・カテゴリ・年代を表示します。推定年は≈、改訂版の年はrevisedを添えます。カーソルが外れると件数表示へ戻り、パン中はホバー表示を解除します。一覧の作品にホバーまたはキーボードでフォーカスした場合も同じ表示です。長い表示は省略し、フッターの標準ツールチップで全文を確認できます。

ジャンル名のクリックでも、星群への拡大・移動を約520msで滑らかに行います。Star・Timeline共通で、モーション低減設定では即時移動します。

## 2026-10-06のカタログ追加

agentic-gamedev-gamesのREADME内9作品を著者指定で追加し、現在522作品・17分類です。ZIG SABER→BLINK SCOPEをone_button先頭、OVERTURN→HEAD RUSH→TWIN VECTOR→UNDERTOW→WRECKFALL→SKYHAUL→DRAFT LINEをbrowser先頭に追加しました。全9作品は2026年。DRAFT LINE・WRECKFALLはitch.ioへのdetailリンクです。画像色は435件で抽出、67件が有彩色少、20件が画像URL未設定。従来513行は履歴CSVに保存しています。

## 2026-11-05のカタログ追加と並びの修正

著者指定で5作品を正規CSVのbrowserへ追加し、現在527作品・17分類です（one_button 247、flash 114、browser 104）。PILEUP（agentic-gamedev-games、旧作のcrisp-game-lib PILEUPとは別行）とPARALLAXIAは、同日の再取り込みで作者の上流CSVの位置になりました（下記）。VOLT KEEPER→COMET SLASH→CHAIN DRIFT（crisp-game-lib-12-games）はDRAFT LINEの直後に置きました。5作品の年は著者が2026年と確定しました（2026-11-05）。画像色は440件で抽出、67件が有彩色少、20件が画像URL未設定です。

同時に、2026-10-06生成のworks.jsonが正規CSVと食い違っていた点を解消しました。CSVはその生成の4分後にPAKU PAKU→ZIG SABER→BLINK SCOPEの順へ変わっていましたが、works.jsonは古い順のままでした（作品の内容は一致、ハッシュのみ不一致）。上の2026-10-06節の「one_button先頭」は当時の生成物についての記述です。

CHAIN DRIFT・COMET SLASH・VOLT KEEPERは調査済みのvariantがカタログ行と結び付き、Mechanics / Axesで年を持つようになりました。同日、著者の指示（「a」）でPARALLAXIA・PILEUPの第1段階を調査し（[PARALLAXIA](games/mechanics/parallaxia/README.md)、[PILEUP](games/mechanics/pileup-getaway/README.md)）、Atlasを作り直しました。variantは524件になり、射影は全体を引き直しています。群は3段とも数（33・43・40）も構成も変わらず、新しい2作品はどの群にも入りません（最も近い作品との距離はPARALLAXIAが0.632、PILEUPが0.661）。群の名前はh0.60-21とh0.65-13で3つのtokenの1つが入れ替わり、確かな群の判定は変わっていません。既存522 variantの「似ている作品」上位3本も変わっていません。`tests/` の作品数を527、Mechanics一覧のvariant数を524に更新し、全検査がChromium（ヘッドレス、外部画像遮断）で通りました。PNGは更新していません。Flashの置き場の変更（`flash-browser/shared` → `games`）は星図から参照していないため、影響はありません。

## 2026-11-05の上流CSVの再取り込み（Flashのリンク）

作者の上流CSV（games-web-pages）の2026-10-25の更新を取り込みました。Flash 114作品のリンクと画像は `https://abagames.sakura.ne.jp/flash/<slug>/` になり（slugは `flash-browser/games/` と一致）、111作品のリンク種別がdetailからplayになりました。そのためプレイ先の絞り込みは456件です。browserの並びも作者のものに合わせました。上流にない12-gamesの3作品は残しています。

作品IDは題名とリンクから作るので、Flash 114作品のIDが変わりました。色は新しい画像から取り直し、抽出449件、有彩色少75件、画像URL未設定3件です（URLがある524件はすべて取得・分析できました）。Atlasは作品IDの付け替えだけで、特徴・距離・近傍・群・射影座標は変わっていません。全検査がChromium（ヘッドレス、外部画像遮断）で通りました。

## 2026-11-05のNoiz2saのvariant統合

著者の判断で、難度だけが違うNoiz2saのendless 4 variantを1つに統合し、variantは521件になりました。射影は全体を引き直しています。群の数は3段とも変わりません（33・43・40）。h0.60のNoiz2saを含む群（A7Xpg・Labyracer・PARSEC47など、9→6）が確かな群になり、名前が表示されるようになりました。h0.65の群（17→13）からはNoiz2saの3点とBADDALIONが外れ、名前の3語が変わりました。`tests/mechanics.cjs` のvariant数を521に更新し、全検査が通りました。

## 2026-11-05の回復の慣習の除外と「近い作品なし」

[token点検の追補](atlas-token-audit.md)の著者判断で、プレイヤーのミス・出現後の無敵の行（13 variant・26行）をAtlasのtokenから外しました（生成器0.8.0、feature `tokens-0.7`）。Titanionは記録を復帰の無敵とCLASSICの捕獲beamの無敵に分け、復帰の側だけを外しています。似ている作品3本が変わったのは521中24です。群は細かい段33（確か26）、中間43（13）、粗い段39（14）。

詳細の「Similar games」と地図の近傍の線は、距離が `close_limit` 未満の作品だけになり、1件もなければ「No close games」と表示します。`neighbors.json` は従来どおり3本を持ち、各本に `close` を付けます。しきい値は `scripts/build-atlas.py` の `CLOSE_LIMIT` で、著者の判断により0.6です（2026-11-05）。521中54（10%）が「No close games」になり、3本のうち1,309本が表示されます。`tests/close-neighbours.cjs` で両方の場合を確かめます。

PARALLAXIAとPILEUPの記録の分類を既存の記録に揃えたので（2026-11-05、[PARALLAXIA](games/mechanics/parallaxia/README.md)）、PARALLAXIAの最近傍はPARSEC47（0.599）になりました。「No close games」は53件です。

## 2026-11-05のAxesビューの廃止

著者の判断で、Axesビューを外しました。AutomationとIsolationはColorに、Signal varietyはInputのDiscreteの分割（one kind / several kinds）に、Role swapsを含む全指標はMechanicsの一覧の並べ替え（Sort）に移しました。生成物は変えていません。分析と判断は[DESIGN.md](DESIGN.md#axesビューの廃止--2026-11-05)にあります。`tests/mechanics.cjs` を新しい動作に合わせて更新し、全検査がChromium（ヘッドレス、外部画像遮断）で通りました。PNGは更新していません。

## 2026-11-05の一覧の統合

著者の判断で、Map / Listの切り替えをなくし、一覧をSearchの欄に統合しました。検索語が空なら現在のビューの作品をすべて並べ（以前の60件の上限はなくした）、MechanicsではSortで並べ替えます。一覧はビューの切り替えに追従し、詳細を閉じると選んだ行へ戻ります。`L`キーと画像を並べた表示（グリッド）はなくなりました。経緯は[DESIGN.md](DESIGN.md#一覧の検索欄への統合--2026-11-05)。検査を新しい動作に合わせて更新し、全検査がChromium（ヘッドレス、外部画像遮断）で通りました。PNGは更新していません（`mobile-list.png`は以前の一覧の画像のまま）。

## 2026-11-05のGroup色の廃止

著者の判断で、ColorのGroupを外しました。粗い段の確かな群は14で143 variant（27%）しか含まず、色にすると大半が灰色になるためです。群は地図の影・名前・群のカード・詳細の「Groups」で引き続き示します。経緯は[DESIGN.md](DESIGN.md#group色の廃止--2026-11-05)。全検査が通りました。

## 2026-11-05のNone色の廃止

著者の判断で、ColorのNone（全点を同じ中立色で塗る）を外しました。検索の絞り込み・規則の骨格の強調・選択は、点の色に関係なく薄さと輪で示すため、中立色の役割がほとんどありませんでした。経緯は[DESIGN.md](DESIGN.md#none色の廃止--2026-11-05)。全検査が通りました。

## 2026-11-05の画像の色枠

著者の判断で、拡大して点が作品画像に替わったとき、画像の外周に現在の色（Year・Platform・Input・Automation・Isolation）の1pxの四角い枠を描くようにしました。Imageでは枠を付けません（色が画像そのものに由来するため）。経緯は[DESIGN.md](DESIGN.md#画像の色枠--2026-11-05)。`tests/mechanics.cjs` で枠が色に従うこととImageで枠がないことを画素で確かめ、全検査が通りました。この環境では外部画像の取得が遮断されていたため、実際の画像の上での見え方は確認していません。

## 2026-11-05の接触の主体の記入

HOARD SPOUTとTURTLE TIDEの記録で、actor・targetがnullだった接触の行を原資料で確かめて記入したので（[第1段階調査記録](games/mechanics-stage1.md)の同日の段落）、Atlasの生成物を作り直しました。HOARD SPOUTの近傍からPHASERUNが外れました（[試行2](atlas-trial-2.md)で指摘された問題）。近傍が変わったのはHOARD SPOUT・PHASERUN・MISSILE GUIDEの3作品で、ほかは距離だけが変わりました。生成器とtokenの定義は変えていません。

## 2026-11-05の定期的な加点の分離

著者の判断で、記録の語彙0.4にtriggerの`periodic`（毎updateや一定の間隔の到来による加点）が加わり、得点の`timeout` 70行のうち46行が`periodic`へ移りました（[第1段階調査記録](games/mechanics-stage1.md)の同日の段落）。Atlasの生成物を作り直し、似ている作品3本が変わったのは521中26です。`mechanics.js`は`periodic`を「Scores over time or distance (periodic)」、残る`timeout`を「Scores when a timer fires (timeout)」と表示します。生成器は変えていません。ブラウザ試験のPAKU PAKUのグループの確認は、固定の「6 games」をやめて`clusters.json`から期待値を作る形にしました（PAKU PAKUの群は今回不安定になり、表示されません）。

## 2026-11-05の敵の出現の猶予

著者の判断で、Labyracerの敵の出現後の猶予（記録で分けた2行）を、自機の無敵と同じ慣習としてtokenから外しました（`ENEMY_SPAWN_GRACE`、tokenの集合は変わらないのでfeatureの版は`tokens-0.7`のまま）。同日にTYPINGCOMMANDの時間の行の分類を直したので、Atlasの生成物を作り直しました。

## 2026-11-05の難度変化の付け替え

難度変化でtargetがpositionだった行のうち69行を、移動量を表すspeedの算出状態へ付け替えた（[第1段階調査記録](games/mechanics-stage1.md)の同日の段落）ので、Atlasを作り直しました。似ている作品3本が変わったのは521中64です。ブラウザ試験の入れ子の群の確認は、固定のSUB JUMP（小さい群が不安定になった）をやめ、`clusters.json`から2つの表示される群を持つ作品を選ぶ形にしました。

## 2026-11-05のdurationの整理

記録の`duration`のうち処理順の27行を`sequence`、周期の4行を`frequency`へ移した（[第1段階調査記録](games/mechanics-stage1.md)の同日の段落）ので、Atlasの生成物を作り直しました。ブラウザ試験の「どの群にも入らない作品」と「入れ子の群」の確認は、固定の作品名（GRAVITY BOMB・SUB JUMP）をやめて`clusters.json`から選ぶ形にしました。

## 2026-11-05の残り距離のdistance

語彙0.5でstateの分類に`distance`（次の出現までなどの残り距離、74件）を加えた（[第1段階調査記録](games/mechanics-stage1.md)の同日の段落）ので、Atlasを作り直しました。似ている作品3本が変わったのは、durationの整理と合わせて521中110です。`mechanics.js`は残り距離を「Tracks a distance to the next event」、その難度変化を「Distances to the next event get shorter over play」と表示します。確かな群のうち名前に使うtokenがない群（粗い段の68作品）が初めて現れたので、地図には名前を出さず、カードと一覧では「A group with no distinctive rules」と示します（[DESIGN.md](DESIGN.md)）。

## 2026-11-05の残り距離の追加

記録で、原資料を読み直した残り距離9件を`distance`へ移した（[第1段階調査記録](games/mechanics-stage1.md)の同日の段落）ので、Atlasの生成物を作り直しました。生成器・表示は変えていません。

## 2026-11-05のnullの相互作用

actor・targetがともにnullの相互作用のうち、効果がentity 1つだけに作用する25行のtargetを埋めた（[第1段階調査記録](games/mechanics-stage1.md)の同日の段落）ので、Atlasの生成物を作り直しました。生成器・表示は変えていません。

## 2026-11-05のきっかけを持たない継続処理（tokens-0.8）

記録で、得点以外の毎updateの継続処理251行のtriggerをnull（きっかけなし）にした（[第1段階調査記録](games/mechanics-stage1.md)の同日の段落）。生成器はnullのtriggerからきっかけのtoken（`trigger_op`）を作らない（生成器、feature `tokens-0.8`、`mechanics.js`の対応版も更新）。「A timer (timeout) causes movement」を持つ作品は36%から17%になり、似ている作品3本が変わったのは521中71です。

## 2026-11-06のよくあるtokenの整理（tokens-0.9）と閾値の決め直し

著者の判断で、4割以上のvariantが持つtoken 32個を整理した（記録は変えない）。共通のtokenは似ている根拠にならないためである。

- **既定値を削る（8個）**：リアルタイム、入力と無関係に時間が進む、2D、端あり、連続空間、終わりなし、固定カメラ、スクロールなし。少数派の値（ターン制、3D・1D、端なし・wrap、grid、stages等）は別のtokenとして残る。1つのvariantが複数の値を持つ場合も、削るのは多数派の値だけ。
- **反対側に置き換える（3個）**：得点を持つ→「Tracks no score」、移動する→「Has no move action」、押し続けて操作→「No input acts while held」。不在のtokenは、その欄（state一覧・行動一覧・入力）全体の根拠claimに基づく。
- **削る（14個）**：stateを持つか（位置・難度・速さ・時間・モード・倍率・配置・向き）、大まかなきっかけ（接触→状態変化・接触→破壊・閾値→状態変化・接触→得点・閾値→破壊）、時間で難度が上がる。
- **残す（7個）**：ほぼ半々で反対側が自然に決まらないもの（押す、保持、一瞬の入力、接触で終了、自動で動く、倍率）と、反対側が複数ある「ミスしても続く」。

作品どうしの距離が全体に大きくなった（中央値0.77→0.91）ので、著者の判断で閾値を新しい分布から決め直した。群を切る高さは0.50・0.60・0.65から0.64・0.73・0.76へ（各段で群に入るvariantが変更前とほぼ同じ153・326・380）、`close_limit`は0.6から0.7へ（近い作品なしが51、変更前56）。似ている作品3本が変わったのは521中477（重なりの平均0.58）。規則の量と孤立度の相関（rho）は0.02から0.19に上がった。ブラウザ試験の粗い段のIDは、固定の`h0.65`をやめて`clusters.json`から取る。

## 2026-11-06の操作の目的と著者のタグ（tokens-1.0）

[見落としの点検](atlas-omission-audit.md)の著者判断で、記録の語彙0.6に操作の目的`purpose`とゲーム単位の`mechanic_tags`を加え、全521記録に付けた。語彙は著者の2023年のメカニクスタグ（[写し](sources/mechanic-tags-2023.md)）による。生成器0.9.0・feature `tokens-1.0`で、カテゴリPurpose（重み1.5）とMechanic tags（重み0.5）を加えた。Mechanic tagsは、両方の作品がタグを持つときだけ比べ、調査者の判断（推定）のタグもtokenにする。ビューアは2つのカテゴリと新しいtokenの表記（「Hold to extend (purpose)」「Mechanic tag “player: string”」など）に対応した。似ている作品3本が変わったのは521中402（重なりの平均0.61）、近い作品なしは56（変更前51）。`close_limit`と群を切る高さは変えていない。

同日、著者の判断で、場（field）の空間・形の16タグもMechanic tagsに入れた（題材の3タグは入れない）。著者のタグを81記録に101件写し、タグのない作品に調査者の判断で163記録に199件付けた。重みは0.5のままとした（試算では、上げても伸縮の作品のまとまりは良くならず、近傍の入れ替わりが増えるだけだった）。場のタグを加える前と比べ、似ている作品3本が変わったのは521中113（重なりの平均0.92）、近い作品なしは62（加える前56）。

続けて、著者の判断で、操作の分類を言い直すだけの目的（移動の操作の目的がmove、など）には「入力→目的」のtokenを出さないことにした（生成器0.9.1、feature `tokens-1.1`）。Inputの「入力→操作」と同じことを二重に数えていたためである。`purpose=…`のtokenは残す。Purposeの重みは1.5のまま。整理の前と比べて似ている作品3本が変わったのは521中183（重なりの平均0.86）、近い作品なしは58。経過は[見落としの点検](atlas-omission-audit.md)の「意味の重なるtokenの整理」。

さらに、著者の判断で、押すキーの選び方そのものが操作の内容になる入力（キーの配置が画面の位置に対応する、文字や数字を打つ）を、記録の信号の`key_range: whole_keyboard`で表した（6作品）。生成器0.9.2・feature `tokens-1.2`で、Inputのtoken `key_range=whole_keyboard`になる。似ている作品3本が変わったのは521中5。

続けて、著者の判断で、記録の操作の分類transformとmanipulateの境目を定め（体の形を変えるか、それ以外の状態を変えるか）、22の操作を振り分け直した。SIN CARの操作に目的extendも付けた。生成器とfeatureの版は変えていない。似ている作品3本が変わったのは521中40。SINE CIRCUSとSIN CAR（0.880→0.762）、TAPE JとBOX SNAKEが互いの近傍に入った。経過は[見落としの点検](atlas-omission-audit.md)。

同日、著者の判断でBallBlastの記録にタグ2つを足し、輪を自機から外した。似ている作品3本が変わったのはBallBlastだけで、B BLASTが1位（0.778→0.752）になった。経過は[見落としの点検](atlas-omission-audit.md)。

同日、著者の判断でBOXINBOXにタグ3つを足した。似ている作品3本が変わったのはBOXINBOXだけ（3位がWALLALLからSKI GAMEへ）。Noizとの近さ（0.509）は変わらない。経過は[見落としの点検](atlas-omission-audit.md)。

同日、著者の判断でFROM FOUR SIDESにタグを足し、FROM TWO SIDESの記録の書き方を揃えた。2作は0.640から0.408になり、互いの1位になった。似ている作品3本が変わったのは521中10。経過は[見落としの点検](atlas-omission-audit.md)。

同日、近さの点検の試行で出た3件を原資料で確かめ、Noiz2の2記録の星の仕組みの書き方をNoiz2saに揃え、WIPE BLADEの目的にreverse_stateを加えた（RPSは著者のタグどおりで変えない）。Noiz2—Noiz2saは0.742から0.613、WIPE BLADEの1位はWIPER（0.672）になった。似ている作品3本が変わったのは521中7。経過は[見落としの点検](atlas-omission-audit.md)。
