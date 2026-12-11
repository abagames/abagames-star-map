---
title: "SWATH — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
---

# SWATH — メカニクス記録

カタログへ追加した、agentic-gamedev-gamesの見下ろし型アリーナシューティングSWATH（2026、推定）。固定commit `48d3526`の`docs/swath/core.js`（rulesの全体）と、`main.js`の入力から`step`への接続を対象にした。主要ルールを語彙0.6へ接続し、必要15項目を原資料との第二読で確認済み。42の船、level 0〜5、clear後の継続は、同じルールの設定として1つのvariantに含めた。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-1f7ff56b-standard.json](web-1f7ff56b-standard.json) | draft | 自機は動くだけで、武器が自動で狙って撃つ。倒した敵が落とすshardは3.5秒で消え、取ると硬貨1と倍率+1になる。倍率が目盛りを越えるとoverdriveで連射が上がり、被弾でhullと倍率の半分を失う。決まった長さのwaveを20（最後はboss）、wave間のショップで武器・item・familyの部品を買って組み立てる。runの終わりに残った硬貨は1枚10000点。 |

42の船の特性、64のitem、22の武器、5つのfamilyの効果の個々、乱数分布、実行・実プレイ・戦略は後段。
