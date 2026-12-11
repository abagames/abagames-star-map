---
title: "MAKE MAZE — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# MAKE MAZE — メカニクス記録

wallを編集して敵へgoldを回収させ、残留terrainと上scrollを扱う。

主要ルール型付き接続済み、原資料第二読と役分類は継続。

2026-11-05：時間の依存のduration行を、記録済みの説明のとおり処理順（sequence）または周期（frequency）へ移した。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-bd3e8838-standard.json](web-bd3e8838-standard.json) | draft | 操作/state/消費/得点/進行/終了と根拠。 2026-10-20著者判断の語彙0.3で怒っている間の敵を語彙0.3の役breakerとする役の変化を記録し、必要項目確認。 |

2026-10-12継続：HYPER LASER/MAKE MAZEの時間・score trigger/modifier・構造・進行・難度・終了各7slotを第二読。enemy盾local/hold clock保持、goldMinY前update値/row shift if一回、加点減点前後の倍率と非終了損失を補記。各残8slot/役分類・terrain残留は継続、228確認済み維持。全対象goal未達成。

2026-10-12：全15slot第二読、14確認/同enemy怒り壁破壊の役分類1保留。 input adapter/engine内部・実行は未確認。
