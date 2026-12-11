---
title: "RICOCHET PINS — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://raw.githubusercontent.com/abagames/claude-one-button-game-creation/d81f02a0928b35d9c979e9918aa9dc3c2770821b/docs/ricochet_pins/main.ts"]
status: draft
updated: 2026-10-20
---

# RICOCHET PINS — メカニクス記録

固定commitの主要TypeScriptを型付き部分記録へ接続した。同revision配信bundleのdifficulty/end/removeと主要TSとの対応を照合した。全15項目第二読済み、13確認・2不足。2026-10-11にheatの射撃蓄積・冷却・過熱lock・半径増大を再照合した。overheatedはmode、半径はbody_sizeだが、熱量自体の共通分類は保留し、main_state_categoriesとmain_interactionsの不足を維持する。終了後処理などの稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c788be2a-standard.json](web-c788be2a-standard.json) | draft | 主要入力・行動・相互作用・得点・進行・終了の部分記録。 2026-10-20著者判断の語彙0.3でheatを語彙0.3のstate分類loadにし、必要項目確認。 |
