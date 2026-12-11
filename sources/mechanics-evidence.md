---
title: "メカニクス試行の一次資料snapshot"
type: source
tags: [sources, game, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89", "https://www.asahi-net.or.jp/~cs8k-cyu/windows/tf_e.html", "https://github.com/abagames/crisp-game-lib/tree/4042498623a174c30dc553acfcb11487eb888f51", "https://github.com/abagames/1x111/tree/2afae37919f5d8db9d98f6eb04fa61e966f0eda8"]
status: draft
updated: 2026-10-07
---

# メカニクス試行の一次資料snapshot

**Deterministic snapshot**。2026-10-07に選定した固定コミット/配布物/取得ページの元bytesを保存する。同じ固定入力と選択ファイルから同一JSONを再生成できる。何を選ぶかの選択は固定しており、手で作ったルール解釈は含めない。

[mechanics-evidence.json](mechanics-evidence.json)はinputs（URL、コミット、archive hash）とfiles（内部パス、SHA-256、元bytesのbase64）を持つ。CRLFやencodingを正規化しない。配布物全体は永続保存せず、調査したテキストだけを保存する。ライセンスはPAKU PAKUのLICENSE.txt、rRootageのLICENSE.txt、TUMIKI Fightersのreadme_e.txt末尾に含む。実行ファイルは保存・実行しない。

## 収集範囲

- PAKU PAKU：crisp-game-lib-11-gamesの`5f2086b6d8bab3a544d5b4e244c29da451e0389c`からゲーム本体、index.html、README.md、LICENSE.txt。indexの依存指定はcrisp-game-lib@1.1.1。初期試行ではライブラリ本体は範囲外だった。
- TUMIKI Fighters：公式tf0_21.zipの英語READMEと主要Dクラス、pad実装、描画・弾幕rank関連クラス。公式説明ページtf_e.htmlも取得。全stage設定・enemy設定・BulletMLを抽出したものではない。
- rRootage：`1a4e316f0791b16492597f502426352bcacd1f89`のREADME、LICENSE、主要C/C++クラス。全BulletMLや生成bossの調査ではない。
- 第1段階の追加4作：同じcrisp-game-lib-11-games commitのGROWTH / UP 1 WAY / THUNDER / FLIP Oのmain.js。元bytesを維持。
- 共有依存：crisp-game-lib v1.1.1、`4042498623a174c30dc553acfcb11487eb888f51`のpackage.json、LICENSE.txt、main/input/collision/rect/letter/util/vector/loopの8モジュール。CDN配信bundleとのbyte同一性は未確認。
- 収録題名の照合：1x111の`2afae37919f5d8db9d98f6eb04fa61e966f0eda8`のsrc/gameList.ts。111タイトルとカタログの照合用であり、収録版の全ルールを調べた資料ではない。

初期試行の35ファイルから、第1段階追加後は50ファイル、339,051 bytesへ拡張した（2026-10-07）。既存35ファイルのbytesは維持。ライブラリ・収録リストの追加は既存PAKU PAKU記録の未調査slotを自動的に確認済みへ変更しない。

文書、コード、実プレイは別の確認種別。これは取得資料であり、プレイ観察記録ではない。資料からの解釈は[games/mechanics/](../games/mechanics/README.md)、調査判断は[試行結果](../docs/history/mechanics-pilot.md)と[第1段階調査記録](../games/mechanics-stage1.md)へ置く。

## 再生成

既存ローカルGitと取得済みarchive/pageを使用する。外部アクセスはcollectorに含めない。今回の具体的な再生成コマンド：

```sh
python3 scripts/collect-mechanics-evidence.py \
  --paku-repo /home/cs8k/github/crisp-game-lib-11-games \
  --cgl-repo /home/cs8k/github/crisp-game-lib \
  --one-x111-repo /home/cs8k/github/1x111 \
  --tf-archive /tmp/mechanics-tf0_21.zip \
  --rr-archive /tmp/mechanics-rrootage.tar.gz \
  --tf-page /tmp/mechanics-tf.html \
  --output /tmp/mechanics-evidence-reproduced.json
cmp sources/mechanics-evidence.json /tmp/mechanics-evidence-reproduced.json
```

別環境では引数のローカルパスを置き換える。Gitは上記commitを含む必要がある。archiveがない場合の取得先はtf0_21.zipと`https://codeload.github.com/abagames/rrootage/tar.gz/1a4e316f0791b16492597f502426352bcacd1f89`。HTTPページやcodeload再圧縮結果が変わる可能性があるため、inputsのarchive/page hashが違えば同じsnapshotとして再生成せず停止する。別日取得は新snapshotとする。

一時入力が消えた後も、保存済みfilesのbase64から元テキストを復元できる。`python3 scripts/check-game-mechanics.py`が全file hashを再検証する。snapshotだけの検証と外部入力からの再収集・照合は区別する。
