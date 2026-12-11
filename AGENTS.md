# エージェント向けの手順

このリポジトリで作業するエージェントの入口。星図アプリの説明と設計判断は [README.md](README.md) と [DESIGN.md](DESIGN.md)、Mechanicsビューの仕様は [docs/atlas-spec.md](docs/atlas-spec.md)、経過の記録は [docs/history/](docs/history/README.md)、メカニクス記録の規則は [games/mechanics/README.md](games/mechanics/README.md) と [games/mechanics-data-plan.md](games/mechanics-data-plan.md) が正本で、ここは作業の順番と、間違えやすい点だけをまとめる。

## このリポジトリの位置づけ

- 著者のナレッジベース（KB、`abagames-knowledge-base` の `main` be47ee6）の `work-star-map/` から独立した。星図の入力は、分離以降ここが正本である。
  - `sources/abagames_games.csv`：作品カタログ（星図の作品一覧）
  - `games/chronology.csv`：年代台帳（Timelineの年）
  - `games/mechanics/`：メカニクス調査記録（Mechanicsビュー）
- KB側の同じファイルは分離時点の記録で、ここから自動では同期しない。KBへ戻すかどうかは著者が決める。
- 古い記録が根拠として引くKBのページ（11件）は [sources/kb-origin-paths.json](sources/kb-origin-paths.json) に列挙してあり、検査はこの11件だけを手元にファイルがなくても通す。新しい記録はこのリポジトリ内のファイルかURLを根拠にし、この一覧には足さない。
- `docs/history/` の記録（試行の報告、点検、変更の記録）の数字やパスは、今の状態に合わせて書き換えない。そこに出てくる `work-star-map/X` は、今の `X` に当たる。

## 守ること

- **根拠と解釈を分ける。** 確認した事実、著者の言明（原文の引用）、推定を区別する。`(inferred)`・`(unverified)` のラベルは外さない。分からないことは埋めずに「不明」「未確認」と書く。
- **著者が決めること**：
  - 語彙（`vocabulary.json`）の追加・変更
  - variantを分けるかどうか
  - 資料にない公開年
  - 対象外（out_of_scope）にすること
  - Atlasの重みや生成方式の変更
  - KBへ戻すかどうか

  エージェントは案と根拠を示し、決めない。
- **variantの規則**（著者）：難度だけが違う設定はvariantにしない。1つのvariantの設定状態として記録する。終了条件・行動・入力などのルールが違うときだけ分ける。
- 正本のJSON（`stage1-*.json`、`registry.json`、記録）は手で直接直す。作業用の一時スクリプトの出力を正本として再実行しない。JSONは `json.dumps(data, ensure_ascii=False, indent=2) + '\n'` の形式を保つ。
- 著者に頼まれない限り、push・公開・タグ付けはしない。
- **Markdownに日付を書かない**（著者の方針）：作業日、判断の日付、`updated:` を書かない。いつ変えたかはgitの履歴に残る。ゲームの公開年、資料の日付、カタログのスナップショット日（`--snapshot`）は書いてよい。年代台帳（CSV）や記録（JSON）の日付の欄は、これまでどおり埋める。

## 環境

- 閲覧とブラウザテストは、リポジトリのルートで `python3 -m http.server 8765 --bind 127.0.0.1` を起動し、`http://127.0.0.1:8765/` を開く。ハッシュの照合に `crypto.subtle` を使うため、`127.0.0.1` で開くこと。
- Pythonは標準ライブラリだけで動く。例外は射影（`scripts/build-atlas-layout.py`）で、`uv run --no-project` で版を固定して実行する（コマンドはREADMEの「Mechanicsのデータ生成」）。サンドボックスでは `UV_CACHE_DIR` を書ける場所にする。プロジェクトへpipで入れない。
- ブラウザテストと色の生成にはPlaywrightとChromiumを使う。別の場所に導入済みなら、`STAR_MAP_PLAYWRIGHT` にモジュールのパスを渡す。画像のキャッシュは `STAR_MAP_IMAGE_CACHE`（既定は `/tmp/aba-star-map-image-cache`）。
- 著者の手元（WSL）での実例：
  - Playwrightは `STAR_MAP_PLAYWRIGHT=/home/cs8k/github/agentic-gamedev-games/node_modules/playwright`。そのchromiumは `~/.cache/ms-playwright` にある。
  - Claude Codeのサンドボックスでは、コマンドごとにネットワークが分かれる。HTTPサーバーとテストは同じコマンドの中で起動する。サンドボックス内では外部画像の取得が遮断される。
  - `STAR_MAP_IMAGE_CACHE` と `UV_CACHE_DIR` は `$TMPDIR` の下にする。
- `tests/mechanics.cjs` は、外部画像が読めない環境を前提にしている。外部画像が読めるとcanvasが汚染されて失敗する。テストが `tests/*.png` を書き換えた場合は、意図した更新でなければ元に戻す。
- 一連のコマンドをパイプでつなぐときは `set -o pipefail` を付ける。`build-atlas.py` が失敗しても、後段の射影が古いデータで動いてしまうのを防ぐため。

## 検査（変更の最後に必ず実行し、終了コードを確認する）

```sh
python3 scripts/check-game-chronology.py
python3 scripts/check-stage1-survey.py
python3 scripts/check-game-mechanics.py --self-test
python3 scripts/check-stage1-research.py --self-test
python3 tests/data-update.py
python3 tests/atlas-build.py
# 下はHTTPサーバーを同じシェルで起動してから実行する
for t in tests/*.cjs; do node "$t" || echo "FAIL $t"; done
```

## 作品を追加する

新しいゲームを1つ加える手順。複数を加えるときも、作品ごとに1〜3を済ませてから4〜6を1回だけ行う。

### 1. カタログ

1. 著者の上流CSV（games-web-pages）にその作品の行があれば、その値に合わせる。
2. `sources/abagames_games.csv` に行を加える。列は `title,image_url,link_url,link_type,platform_name`。
   - `link_type` は `play` か `detail`。
   - URLがなければ `undefined` と書く。
   - 並び順は上流に合わせる。
3. work IDは `sha256(title + "\0" + link_url)` の先頭16桁。題名かリンクを変えるとIDが変わる。

### 2. 年代

1. `games/chronology.csv` に、その作品の行を加える。追加したPARALLAXIAなどの行が手本になる。
   - `record_id` は `<work_id>:<出来事>`。
   - `catalog_member` は `true`。
   - 根拠は `source_url` に書く（ソースを追加したコミットなど）。
   - `kb_path` と `kb_status` は空にする。
   - コミット日から推した年は `certainty=inferred` とし、`basis` に `(inferred)` を書く。著者が年を述べたときは、日付と原文を添えて `author_reported` の行を別に加える。推定の行は根拠の履歴として残す。
2. 配置CSVを作り直す。

   ```sh
   python3 scripts/export-game-chronology-placement.py --output sources/game-chronology-placement.csv
   python3 scripts/check-game-chronology.py
   ```

### 3. 星図データと色

```sh
python3 scripts/update.py --snapshot YYYY-MM-DD   # YYYY-MM-DD はカタログを更新した日
```

- `data/works.json` と `data/colors.json` が更新される。
- 画像の取得にネットワークが要る。
- この時点で、Categories・Timelineに新しい作品が出る。Mechanicsには、調査済みでない作品として出る。

### 4. メカニクス調査（Mechanicsビューに載せる場合）

調査範囲は [第1段階・Atlas共通チェック表](games/mechanics-data-plan.md#第1段階atlas共通チェック表) の15項目。手順は同じ文書の「調査手順」に従う。手本には最近の記録 [PARALLAXIA](games/mechanics/parallaxia/README.md) を使い、`parallaxia` / `catalog-cce48e4d55a563f6` で各ファイルを検索すると、同じ形の項目が見つかる。

1. **対象台帳** `games/mechanics/stage1-targets.json`：
   - `candidates` に `target_id: "catalog-<work_id>"` の項目を加える。最初は `stage1_status: "started"`。
   - `addition_history` に、日付・作業・理由・`target_ids` を加える。
   - カタログと配置CSVを変えたので、`seed_files` の2つの `sha256` を新しい値にする。
2. **資料の保存**：ゲームのリポジトリをローカルにクローンし、記録の根拠にするファイルを固定コミットで保存する。

   ```sh
   python3 scripts/add-survey-sources.py --target-id catalog-<work_id> --title TITLE --locator <link_url> \
     --repo-url https://github.com/abagames/<repo> --repo-dir <clone> --revision <40桁のcommit> \
     --date YYYY-MM-DD <path> [<path> ...] --write
   ```

   - 資料のsnapshot（sources、route、取得の履歴）と、調査ノートの取得段階の項目を更新する。
   - 実装は `--kind source_code`（既定）、README等は `--kind documentation`。
3. **コード読解の記録** `games/mechanics/stage1-survey-notes.json`：
   - その作品のnoteの `subsequent_reviews` に `review_scope: "complete_game_update_source_read"` を加える。
   - 15 slotそれぞれに `status: "read_unstructured"`・観察・`source_ids`・位置を書く。
4. **型付き記録**：
   - 記録は `games/mechanics/<game_id>/<variant_id>.json`。
     - `game_id` は恒久の短い名前で、題名から自動では作らない。
     - `variant_id` は `<platform>-<主要ソースのsha256先頭8桁>-<mode>` の形（例：`web-de55229d-standard`）。
   - 同じディレクトリに `README.md`（100〜200字の要約と記録の一覧）を置く。
   - `registry.json` の `works` に、作品・variant・`catalog_work_ids`・同一性の根拠を加える。
   - 語彙は `vocabulary.json` の現行版だけを使う。足りない分類があれば、作業を止めて著者に提案する。
5. **項目別チェック** `games/mechanics/stage1-checks.json`：
   - `variants` に、`record_path`・`record_sha256`・8カテゴリ15 slotの採用Pointer・`record_ids`・`claim_ids`・第二読を書く。
   - 記録を直したら、`record_sha256` とslotの `record_ids` を必ず更新する。`record_ids` が欠けると、検査は通るのにAtlasがそのvariantを `check_selection_mismatch` として落とす。
   - role_transitionsの除外は行番号で指定されているので、記録の行は末尾に足す。
6. **台帳の更新**：原資料との第二読を終えたら、対象の `stage1_status` を `required_items_confirmed` にし、`record_paths` と `stop_reason`（確認した範囲と残した範囲）を書く。
7. 検査の4本を通す。

### 5. Atlasの再生成

READMEの「Mechanicsのデータ生成」の3コマンドを順に実行し、`tests/atlas-build.py` を通す。

射影は全体を引き直すので、既存作品の位置も動く。次の変化を数えて報告する。

- 群の数と構成
- 確かな群の名前
- 「似ている作品」上位3本が変わった作品の数
- 新しい作品から最も近い作品とその距離

### 6. テストと記録

- テストに書かれた件数を直す。カタログの件数（今は527）とvariantの件数（今は521）は別の数なので、一括で置換しない。
- 全テストを通す。
- [docs/history/changelog.md](docs/history/changelog.md) の末尾に節を足し、次を書く。
  - 何を加えたか
  - 著者の判断（原文を添える）
  - 上の変化の数
  - テストの結果

## 対象外にすること

上の手順は、新しい作品を星図に加える作業だけを扱う。次の作業は別の作業として、著者が頼んだときに行う。

- 調査範囲の拡張（全敵・全stage、因果、ハードウェアの特徴）
- 語彙やtokenの見直し
- ビューアの機能追加
