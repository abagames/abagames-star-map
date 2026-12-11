---
title: "CHAIN DRIFT — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.github.io/crisp-game-lib-12-games/chain-drift/"]
status: draft
updated: 2026-10-13
---

# CHAIN DRIFT — メカニクス記録

保存commitのmain.jsの主要ルールを型付き接続、全15項目第二読/必要項目確認済み。弾は撃てず、漂っている無害なmineを押し出す。押されたmineは飛んで壁や他のmineに当たると爆発し、巻き込まれたmineが次々に飛んで連鎖する。自分の起こした爆発1個ごとに倍率が上がる。mineを溜めすぎると全部が勝手に爆発する。自分の連鎖の爆発にも当たる。決められた数を爆発させるとround clearで、18 roundで終わる。 保存commit 8c71950のdocs/chain-drift/main.jsを読解した。採用範囲は自機/mine/blast/scavenger/overload/得点/round進行で、lodestone（mineを集め軌道を曲げる）とcapacitor（爆発を吸って遅れて返す）の内部式、shoverSafeの解除条件、音/描画、attractの自動操作、name entry、同梱の設計文書との照合、crisp-game-lib内部、配信pageとの同一性・実行・戦略は未確認。

| Path | Status | Summary |
| --- | --- | --- |
| [web-1460a569-standard.json](web-1460a569-standard.json) | draft | 主要15項目、全15項目第二読済み。 |

[上位の入口](../README.md)
