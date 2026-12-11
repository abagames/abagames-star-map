---
title: "Fangs Out — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java3d/fomw.html"]
status: draft
updated: 2026-10-20
---

# Fangs Out — メカニクス記録

公式page配布の自己展開file同梱sourceとmanualの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。宇宙での戦闘機の一騎打ち（Java3D）。roll/pitchで旋回し、ドッジ機動で加速して横滑り、ジャイレイト機動で推進を切って慣性で進みながら素早く向きを変える。energyを使う3種の武器で相手のshield 100を削る。相手を画面中央に60 update捉えるとlockし、誘導武器の動きが変わる。shieldを0にするか、124秒後に多い方が勝ち。勝つと残りshieldと残り時間に応じてlevelが上がり、相手が強くなる。負けか引き分けでgame over。得点はない。 公式pageのリンク先の実行file（LHAの自己展開形式、fomw_100_beta1.exe）に同梱されたJava source（Fomw/Craft/FG116/CraftKeyOperation/ComOperationと武器3種の該当部）と同梱manualを読解した。COMの行動pattern（ComOperationの各ptnTyp）と武器の追尾計算の細部、3D描画、Java3D環境での実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [java3d-1-00b1-962e5a23-standard.json](java3d-1-00b1-962e5a23-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
