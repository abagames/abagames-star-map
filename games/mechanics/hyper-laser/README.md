---
title: "HYPER LASER — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
updated: 2026-11-05
---

# HYPER LASER — メカニクス記録

保持発射と非保持の移動盾を切り替え、反射laserと盾吸収倍率を扱う。

主要ルール型付き接続済み、原資料第二読と役分類は継続。

2026-11-05：時間の依存のduration行を、記録済みの説明のとおり処理順（sequence）または周期（frequency）へ移した。

2026-11-05：スクロール量・移動量で数える残り距離のstateを、原資料で確かめて語彙0.5のdistanceへ移した（記録の語彙版を0.5へ上げた）。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-0faf1a18-standard.json](web-0faf1a18-standard.json) | draft | 操作/state/消費/得点/進行/終了と根拠。 |

2026-10-12継続：HYPER LASER/MAKE MAZEの時間・score trigger/modifier・構造・進行・難度・終了各7slotを第二読。enemy盾local/hold clock保持、goldMinY前update値/row shift if一回、加点減点前後の倍率と非終了損失を補記。各残8slot/役分類・terrain残留は継続、228確認済み維持。全対象goal未達成。

2026-10-12：game-local全15slot第二読/同player防護・発射とenemy盾obstacle役確認。 input adapter/engine内部・実行は未確認。
