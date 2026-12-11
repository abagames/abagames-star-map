---
title: "SKY GOLF — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
updated: 2026-10-11
---

# SKY GOLF — メカニクス記録

往復照準を押下で固定し、離した時の溜め量で打つ。各ホールに5球を追加し、遅い着地で白い旗地表に触れると進む。水や下落は残球があれば前位置へ戻り、砂は次の打球を弱める。通常scoreはなく残球とコース内時間を表示する。

固定main/共有entry/指定1.1.1の主要ルールを接続。Easy/Medium/Hardはseed/BGM/ホール数3・6・9の差で共通ルールを持つため、この固定版のcourse selectionとして一variantに保持。通常scoreなしでscoringはnot_applicable。共通15項目を第二読し必要項目確認済み。詳細量・全生成・稀な例外・実プレイは後段。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-820cbeb8-standard.json](web-820cbeb8-standard.json) | draft | 主要操作・状態・相互作用・消費・得点・進行・終了と根拠。 |
