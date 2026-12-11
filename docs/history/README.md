# 経過の記録

星図とAtlasを作ってきた過程の記録の索引。ここにある文書は日付を除いて元のまま残し、数字やパスを今の状態に合わせて書き換えない。著者の判断の原文と、その根拠になった集計はここにある。今の仕様と手順は、次の文書にある。

- [README](../../README.md)：起動、構成、検証、データ生成
- [DESIGN.md](../../DESIGN.md)：設計判断
- [Atlasの仕様](../atlas-spec.md)：Mechanicsビューのデータ生成と表示
- [メカニクスデータ拡充方針](../../games/mechanics-data-plan.md)と[メカニクス記録の入口](../../games/mechanics/README.md)：調査と記録の規則

## 文書

| 文書 | 内容 |
| --- | --- |
| [変更の記録](changelog.md) | カタログの追加、記録の直し、tokenの版ごとの変化の数（以前はREADMEにあった節） |
| [メカニクス初期試行](mechanics-pilot.md) | 3作品・6 variantで記録の形と検査を試した結果 |
| [Atlasの拡張案と試行](atlas-plan-and-trials.md) | Mechanicsビューの当初の設計案と、試行1〜3の報告・著者の判断 |
| [Atlasのtoken点検](atlas-token-audits.md) | 不適切・自明なtokenの点検と、見落としの点検 |

第1段階調査の最終の到達状態は[第1段階調査記録](../../games/mechanics-stage1.md)にある。調査の作業ログと引き継ぎ文書は、KBの `archive/` に残っている（このリポジトリにはない）。

## 経過の順

古い順に並べる。

| 出来事 | 記録 |
| --- | --- |
| 原カタログ513行で星図（Star）を作る | [DESIGN.md](../../DESIGN.md) |
| 9作品を追加。Timelineを加える | [変更の記録](changelog.md)、[DESIGN.md](../../DESIGN.md) |
| メカニクス記録の初期試行。Atlasの拡張案 | [初期試行](mechanics-pilot.md)、[拡張案](atlas-plan-and-trials.md#aba-games-atlas-ビューア拡張案) |
| 全ゲームの第1段階調査 | [第1段階調査記録](../../games/mechanics-stage1.md) |
| 試行1：特徴・距離・近傍 | [試行1](atlas-plan-and-trials.md#atlas-試行1の報告特徴距離近傍) |
| 試行2：射影とAxes。Mechanics / Axesビューの初版 | [試行2](atlas-plan-and-trials.md#atlas-試行2の報告射影とaxes) |
| 試行3：群と孤立度。ビューア第2版。tokenの点検 | [試行3](atlas-plan-and-trials.md#atlas-試行3の報告群群の名前規則の量孤立度)、[token点検](atlas-token-audits.md#atlas-token点検不適切な要素と自明な要素) |
| tokenの表記の見直し | [DESIGN.md](../../DESIGN.md) |
| 5作品を追加。Axesビュー・一覧・Group色・None色を廃止。回復の慣習を外す（tokens-0.7） | [変更の記録](changelog.md)、[DESIGN.md](../../DESIGN.md#axesビューの廃止) |
| よくあるtokenの整理（tokens-0.9）。操作の目的と著者のタグ（tokens-1.0〜1.2） | [変更の記録](changelog.md)、[見落としの点検](atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし) |
| KBから独立。経過の文書をここへまとめる | [README](../../README.md) |
