---
title: "Speed Barricade — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/piece/sbrg.html"]
status: draft
updated: 2026-10-20
---

# Speed Barricade — メカニクス記録

公式page配布sourceと配布readmeの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。伸びるbarricadeで敵を壊すaction（P/ECE）。自動で走るmotorを左右に90度曲げると、通った跡がbarricadeとして残る。3台の敵も同じように走り、どれかのbarricadeに当たると壊れて周りの壁ごと消え、1点。自分はshieldが満タンなら1回だけ耐えられ、そうでなければ衝突で終わる。外周に当たるとshieldに関係なく終わる。新しく出る敵は時間とともに賢くなる。 公式page配布のsource zip（sbrg1_1.zip）のP/ECE側C（gamemanager/sbrgの該当部）と配布readmeを読解した。COMの判断（calcWallDistによる回避）の細部、3D描画、USB接続のライブカメラ（sbrg_live）、P/ECE実機での実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [piece-1-1-78110090-standard.json](piece-1-1-78110090-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
