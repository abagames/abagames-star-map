# ABA Games 作品星図

ABA Gamesの作品を星図として並べる、英語UIの静的Webアプリ。

著者のナレッジベース（KB）の `work-star-map/` から独立させました（KB `main` の be47ee6 時点）。分離以降、このリポジトリが星図の入力（作品カタログ `sources/abagames_games.csv`、年代台帳 `games/chronology.csv`、メカニクス調査記録 `games/mechanics/`）の正本です。KB側の同じファイルは分離時点の記録として残り、更新されません。作品の追加などエージェントが作業するときの手順は [AGENTS.md](AGENTS.md) にあります。

経過の記録（試行の報告、点検、変更の記録）は [docs/history/](docs/history/README.md) にまとめてあります。KB内にあった時期の記録に出てくるパス `work-star-map/X` は、このリポジトリの `X` に当たります。KBにだけあるページへのリンク（BACKLOG.md、archive/ など）は、分離時点の参照として残しています。

## 起動

リポジトリルートで実行します。Nodeの依存パッケージは不要です。

```sh
python3 scripts/build-data.py --snapshot 2026-11-05
python3 -m http.server 8765 --bind 127.0.0.1
```

ブラウザで `http://127.0.0.1:8765/` を開きます。

分類名を選択して拡大、ドラッグして移動、ホイール・ピンチ・＋−で拡大縮小します。作品選択で詳細が開きます。ヘッダーの Search は作品の一覧を兼ね、検索語が空なら現在のビューの全作品を並べます。題名・プレイ先リンクで絞り込めます。キーボードでは分類ボタンと Search の一覧からアクセスします。全体ボタンで元の地図に戻ります。

ヘッダーの Categories / Timeline / Mechanics でビューを選びます（C・T・M）。3つは並んだ同格のボタンで、選択中のビューのボタンが押された状態になります。Categories は、以前の Star（カタログ分類ごとの星群）です。Categories / Timeline と Mechanics の間で切り替えると、カタログ項目の点が対応する調査variantの位置へ動きます（複数variantなら分かれ、対応がなければ薄れて消えるか現れます）。Mechanics は、第1段階の主要ルールを調査した521 variantを点にした図です。詳細には似ている作品（元の距離による最大3本と共有する規則の骨格）、比較、規則の構造を表示します。色はフッターの Color で Image / Year / Platform / Input / Automation / Isolation を選べ、選んだ色は全ビュー共通です（作品はビューを替えても同じ色のまま）。Mechanicsでは、Search の一覧を Sort で各指標（Signal variety・Automation・Role swaps・Year・Isolation）の大きい順に並べ替えられます。Axesビューは2026-11-05に廃止しました（[DESIGN.md](DESIGN.md#axesビューの廃止)）。

## 構成

文書：

- [AGENTS.md](AGENTS.md)：エージェントの作業手順（作品の追加、検査）。
- [DESIGN.md](DESIGN.md)：設計判断、参考資料、未検証事項。
- [docs/atlas-spec.md](docs/atlas-spec.md)：Mechanicsビューの仕様（token、距離、近傍、群、射影、指標、表示、再生成）。
- [docs/history/](docs/history/README.md)：経過の記録。Atlasの拡張案と試行1〜3、tokenの点検、メカニクスの初期試行、変更の記録と経過の順。
- [games/mechanics-data-plan.md](games/mechanics-data-plan.md)、[games/mechanics/README.md](games/mechanics/README.md)、[games/mechanics-stage1.md](games/mechanics-stage1.md)：メカニクス調査の方針、記録の規則、第1段階の到達状態。

コードとデータ：

- `index.html`、`style.css`、`app.js`、`mechanics.js`：依存のないブラウザ実装。`mechanics.js` はMechanicsデータの読込と検証、色、tokenの表記。
- `scripts/build-data.py`：元CSVを読み、安定したIDとソースハッシュを付けてJSONを生成。
- `scripts/update.py`、`scripts/sync-ledgers.py`：カタログの更新から星図データまでの処理と、台帳の同期（「CSV更新後のワークフロー」）。
- `data/works.json`：2026-08-15の原カタログに、指定9作品と指定5作品を追加した527行。元の文字列とURLを保持。
- `scripts/build-atlas.py`、`scripts/build-atlas-layout.py`、`scripts/build-atlas-clusters.py`、`tests/atlas-build.py`、`data/atlas/`：Mechanicsの生成器（射影は`uv`で版を固定して実行）・検査・生成物。
- `scripts/analyze-atlas.py`（試行1の集計）、`scripts/audit-omissions.py`（見落としの点検。著者のタグのリポジトリを手元に取得して実行）、`scripts/audit-pair-candidates.py`（近さを点検する組の候補）：点検用の集計。
- `tests/browser.cjs` ほか：Playwrightによる操作・データ・表示確認。`tests/mechanics.cjs` はMechanics（色・一覧の並べ替えを含む）。

## 範囲

遠景は星群、拡大時は作品画像を表示します。星の色は作品画像の特徴色です（白：有彩色が少ない、灰：未取得）。星の大小は人気や重要性を表しません。Starの初期全景では小分類を含む全17カテゴリ名を表示します。ラベルは星群の上端の近くに置き、重なる場合だけ近傍へ調整して線で対応を示します。Timelineの小分類名は拡大時に現れます。

527件はゲームとツールを含むカタログ収録数であり、生涯作品数ではありません。著者指定のagentic-gamedev-gamesの9作品と5作品を追加済みです。公開先が `undefined` の5件も残し、リンクボタンを表示しません。画像未設定・取得失敗はタイトルで代替します。

画像は元サイトから取得します。ネットワーク状況や外部サイトの状態で表示できない場合があります。画像のローカル保存はしていません。`play` はCSVのリンク分類であり、現行ブラウザで遊べることの保証ではありません。KB記録はローカルサーバーのMarkdownへのリンクです。公開版ではその閲覧方法を別途整備します。

## 検証

Playwrightが使える環境で `node tests/browser.cjs` を実行します。別の場所に導入済みの場合は、`STAR_MAP_PLAYWRIGHT` にそのモジュールへのパスを指定します。HTTPサーバーを先に起動してください。

Chromium（ヘッドレス）で、既存7検査に加えて `tests/mechanics.cjs` を確認した。対象は、初回だけのデータ読込とハッシュ照合、選択を保ったビュー切替（基準点の画面位置が1px以内）、似ている作品3本と比較・Escapeでの復帰、複数variantの選択、対象外作品の説明と位置を作らないこと、色のビュー別記憶、重なった点の候補一覧、Axesの値と並べ方・軸の変更、モーション低減、一覧のキーボード操作、variantへの直接リンク、390px・320pxのヘッダー、ハッシュ不一致時の拒否。第2版で加えた群（縮尺による段、確かな群だけの名前、群のカード、直接リンク）、寄与バー、共有点を光らせる件数、Group色、Rule count・Isolationの目盛りと注記、`timeout`の表記も確認した。同環境の連続パンのフレーム間隔p95は約17ms、点の選択から詳細表示までp95は約30ms（Star・Mechanics・Axes）。この環境では外部画像の取得が遮断されていたため、`tests/` の既存PNGは更新していない（`mechanics.png` は画像なしの状態）。実機・人間による探索評価は未実施。

Chromiumで522件・17分類、検索、作品選択、個別URLからの復元、340件への絞り込み、公開先未設定、一覧、390px幅の詳細表示、未捕捉例外なしを確認。全景・PC・モバイルのPNGは `tests/` に保存。外部画像は一部の取得を確認し、全画像の可用性は検証していません。実機での操作感・人間による探索評価は未実施です。

## Mechanicsのデータ生成

正規調査JSONと項目別チェックから、`data/atlas/` の7ファイルを作ります。ブラウザは生成済みのファイルを読むだけで、距離や射影を計算しません。各ファイルの中身と生成の規則は [Atlasの仕様](docs/atlas-spec.md) にあります。

```sh
python3 scripts/build-atlas.py        # 特徴・距離・近傍（標準ライブラリ）。古いlayouts.jsonは消す
UV_CACHE_DIR=<書き込める場所> uv run --no-project --python 3.12 \
  --with umap-learn==0.5.7 --with numpy==2.0.2 --with scipy==1.14.1 --with scikit-learn==1.5.2 \
  --with numba==0.60.0 --with llvmlite==0.43.0 --with pynndescent==0.5.13 \
  --with joblib==1.4.2 --with threadpoolctl==3.5.0 --with tqdm==4.66.5 \
  python scripts/build-atlas-layout.py # 射影と指標。古いclusters.jsonは消す
python3 scripts/build-atlas-clusters.py # 群とIsolation（標準ライブラリ）
python3 tests/atlas-build.py
```

projectのPythonへパッケージを入れず、`uv` で版を固定して実行します。ブラウザは `manifest.json` の版と各ファイルのSHA-256を照合し、一致しない場合はMechanicsを表示せず理由を出します（Categories / Timelineはそのまま使えます）。ハッシュの照合には `crypto.subtle` が要るため、`127.0.0.1` などの安全な文脈で開きます。調査記録・チェック記録・カタログ（`data/works.json`）を更新したら、3つとも順に再実行します。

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

更新処理は、台帳の同期 → 一時HTTPサーバーの起動 → CSVからデータ生成 → 代表色の更新 → ID・URL・ハッシュの照合 → JavaScript構文確認までを行います。既存の閲覧サーバーとポートは競合しません。終了後に星図を再読み込みしてください。失敗時は生成JSONと台帳を更新前へ戻します。同時更新は拒否します。

色生成にはcurl・Node・PlaywrightとChromiumが必要です。この環境では、導入済みPlaywrightを指定して実行できます。

```sh
STAR_MAP_PLAYWRIGHT=/home/cs8k/github/agentic-gamedev-games/node_modules/playwright \
  python3 scripts/update.py --snapshot YYYY-MM-DD
```

収集日は実行日・公開日ではなく、そのCSVを取得した日を指定します。作品数、分類数、Helpの件数、画面の収録日はデータから更新されます。新分類は既存星群の外側へ自動配置します。追加・削除で分類内の配置は変わる場合があります。

同じIDと画像URLの色は再利用し、削除された項目の色は取り除きます。画像URLを変えずに画像の内容だけ更新した場合は `--refresh-colors` を指定すると全画像を再取得・分析します。失敗した色だけ再試行する場合は `--retry-unavailable` を指定します。画像取得の失敗は灰色として記録し、CSVの形式エラーやブラウザ起動失敗とは区別します。

台帳の同期（`scripts/sync-ledgers.py`）は、カタログに加わった作品について、年代台帳に年が未確認の行を、メカニクスの対象台帳に未着手の候補を足し、配置CSVと台帳のハッシュ・行番号を更新します。作品の削除や題名・リンクの変更は「decide:」として報告するだけで、台帳は書き換えません。年を決める作業とメカニクスの調査は、[AGENTS.md](AGENTS.md)の「作品を追加する」の手順で別に行います。

この処理は星図の派生データを更新します。公開先への配信は別の作業です（KBの `games/catalog.md` など、KB側のページはもう更新しません）。

## 年代を横軸にしたTimeline

ヘッダーの「Timeline」またはTキーで切り替えます。横軸は年代、縦方向は元カタログのカテゴリ。星の色・作品選択・検索・絞り込み・拡大縮小は共通です。同年・同カテゴリの作品は年の帯内で3列に並べ、列の位置に月日や順序の意味はありません。年の範囲がある資料は開始年へ置き、詳細に範囲を表示します。

527作品すべての配置年をgames/chronology.csvから取り込みます。公開年代候補382、改訂版17、仮配置128を含み、全作品の初公開年が確定したという意味ではありません。詳細に年・範囲と英語の推定注記を表示します。

年代台帳の更新後は `python3 scripts/build-data.py --snapshot 2026-11-05` で年代を再取り込みできます。このsnapshotは現在のカタログ更新日です。原513行の収集日は2026-08-15です。通常のupdate.pyにも同じ取り込み処理が含まれます。配置の優先順位・矛盾検出は配置エクスポーター（`scripts/export-game-chronology-placement.py`、KBから移した）を再利用し、正規CSVを変更しません。新規作品の年が未登録ならUnknownの帯へ置きます。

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
