---
title: "soniper — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/soniper"]
status: draft
updated: 2026-10-22
---

# soniper — メカニクス記録

固定commitの主要TypeScriptを型付き部分記録へ接続した。共通依存照合と全15項目第二読は未完了。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-da683616-standard.json](web-da683616-standard.json) | draft | 主要入力・行動・相互作用・得点・進行・終了の部分記録。 2026-10-22補完で必要項目確認：盤面番号をlevel、段階をmode、選んだ箱をpositionに分類。animation中の入力停止、短いtapでの解放の消失、盤外解放、経路探索の上限（99展開・掃引9回）をコードから記録。 |

level経路/達成判定・button release・共通更新順を照合済み。generator/pointer接続と全15項目第二読は未完了。

generator/pointer/inputを照合しmouse/touch mappingを補完。random/pattern依存と全15項目第二読/実結果は未完了。

全15項目第二読済み、12確認・3不足。state/space分類と経路/生成/入力実結果の不足を保持。

2026-10-22：保存原資料の再読で不足だった項目を補完し、全15項目が必要項目確認になった（内容は表の要約と記録JSONのr3-*根拠）。上の段落にある不足の記述はそれ以前の状態である。
