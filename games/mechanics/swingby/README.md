---
title: "SWINGBY — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# SWINGBY — メカニクス記録

保持で速度方向を右へ曲げ、星の重力を受けながら飛ぶ。星への接触は減速と損傷蓄積を生み、離れると損傷が回復する。得点は累積移動距離ではなく原点からの距離を毎frame代入するため、原点へ戻れば減る。

固定main/共有entry/指定engineの主要ルールを接続。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

2026-11-05：定期的な加点の得点イベントを原資料で確かめ、triggerを語彙0.4の`periodic`へ移した（記録の語彙版を0.4へ上げた）。

2026-11-05：得点以外で毎update行う継続処理のtriggerを、時間切れ（timeout）ではなくきっかけなし（null）にした。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-680c6baa-standard.json](web-680c6baa-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
