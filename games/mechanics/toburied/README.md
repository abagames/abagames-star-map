---
title: "TOBURIED — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/tobitaro"]
status: draft
updated: 2026-10-22
---

# TOBURIED — メカニクス記録

固定commitの主要TypeScriptとactor/terminal/common/input/random依存を照合し、全15項目を第二読した。12項目確認・3項目不足。第1段階完了扱いにはしていない。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c3957e1f-standard.json](web-c3957e1f-standard.json) | draft | 主要入力・行動・相互作用・得点・進行・終了の部分記録。 2026-10-22補完で必要項目確認：extend要求flagをmode、金の跡をmovement_trace、掘った壁をterrain_changeに分類。接触の順と致命傷の後も続く判定（複数敵・heart）をコードから記録。 |

倍率はgold以外への移動で0、timer失効で1へ戻る。回復要求はlife満タン時にも消費される。状態分類・地形/金の保持scopeの型付き接続とfatal後の同時処理の実結果は不足として残す。

2026-10-22：保存原資料の再読で不足だった項目を補完し、全15項目が必要項目確認になった（内容は表の要約と記録JSONのr3-*根拠）。上の段落にある不足の記述はそれ以前の状態である。
