---
title: "CYWALL — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# CYWALL — メカニクス記録

保存main.jsのhash版から主要ルールを型付き部分接続した。同commit entry/linked1.0.2 engineのcacheを照合し全15項目第二読済み。11確認・4不足。主要分類/重要typed効果と限定実frame結果不足を保持。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-866e7dfc-standard.json](web-866e7dfc-standard.json) | draft | 17セクションの主要ルール部分記録。 2026-10-22補完で必要項目確認：circleのnext参照を語彙0.3のlinked_to、いるcircleをposition、回転角をorientationに分類。中心の危険の役の付け外しと、end()の後も続く参照の移動を記録。 |

全15項目第二読（2026-10-08）。circle.nextは移動先個体を保持するが既存relationship語彙へ未対応。選択による中心安全/危険の役分類、主要状態と終了後処理のtyped接続を不足として保持。

2026-10-22：保存原資料の再読で不足だった項目を補完し、全15項目が必要項目確認になった（内容は表の要約と記録JSONのr3-*根拠）。上の段落にある不足の記述はそれ以前の状態である。
