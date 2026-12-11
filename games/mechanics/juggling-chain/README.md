---
title: "JUGGLING CHAIN — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
updated: 2026-11-05
---

# JUGGLING CHAIN — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。linked engineの主要入力/描画/得点/終了を照合し全15項目第二読済み。12確認・3不足。主要分類/効果/画像等の不足を保持。

2026-11-05：時間の依存のduration行を、記録済みの説明のとおり処理順（sequence）または周期（frequency）へ移した。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-eb36f51a-standard.json](web-eb36f51a-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：同commitの画像3枚を追加取得して当たり判定の大きさ（ball 7×7、矢5×8）を確定。向き・角度をorientation、破損をmodeに分類し、破損と復活を同一instanceの役の変化として記録。 |

固定commitのentry HTMLとリンクengine bundleを保存し、difficulty=ticks/3600+1、描画順collision、remove/end/addScoreを照合した。endは呼出元を中断しない。入力adapter/全15項目第二読と主要分類、画像範囲/実frame結果の確認は残る。

全15項目第二読（2026-10-08）。前frame survivor count加点・同frame復活とendの順序を補完。破損/復活の役分類、主要状態カテゴリ、外部画像の実衝突範囲確認が残る。
