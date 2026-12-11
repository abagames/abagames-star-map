---
title: "Noiz2sa — メカニクス記録"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/windows/noiz2sa0_52.zip"]
status: draft
updated: 2026-11-05
---

# Noiz2sa — メカニクス記録

公式配布0.52の通常stage1..10選択群とendlessを分けて主要ルールを接続（endlessの4難度は2026-11-05に1 variantへ統合）。原資料第二読は未完了。bullet消去と別bonus生成、bonus価値増減、残機extend、scene進行を記録した。全pattern/実行/戦略は未確認。

2026-11-05：時間の依存のduration行を、記録済みの説明のとおり処理順（sequence）または周期（frequency）へ移した。

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [windows-0-52-95975914-stage-set.json](windows-0-52-95975914-stage-set.json) | draft | stage-set、主要15項目と根拠。 |
| [windows-0-52-95975914-endless.json](windows-0-52-95975914-endless.json) | draft | endless（ENDLESS/HARD/EXTREME/INSANEの4難度を含む）、主要15項目と根拠。 |

2026-10-12：全5variant計75slotを原資料第二読・必要項目確認済み。旧scene由来初期無敵、同player target解除/再受容、mode別負荷slowdown/成功終端、別bonus生成を補修。全pattern/稀例外/実行/戦略は未確認。

## endlessの4難度の統合（2026-11-05）

著者の指摘（「難度の違いだけなので、variantは不要では？」）を受けて記録を比べ、著者の判断（「a 推奨で進めよ」）で、endless・endless-hard・endless-extreme・endless-insaneの4 variantを`windows-0-52-95975914-endless`の1つに統合した。原資料（noiz2sa.cの`stagePrm`、barragemanager.ccの`initBarrages`、foe.ccの負荷slowdown）で確かめた違いは次のとおりで、行動・相互作用・得点・終了の構造は共通だった。

| 難度 | seed | 開始level | 増分 | slowdownの閾値 |
| --- | --- | --- | --- | --- |
| ENDLESS | -3 | 5 | 0.7 | 80 |
| HARD | -1 | 10 | 1.2 | 100 |
| EXTREME | -4 | 15 | 1.8 | 120 |
| INSANE | -2 | 16 | 1.8 | なし（scene移行で敵も消さない） |

難度は状態`endless-difficulty`（configuration）として記録し、各状態の初期値はnotesへ移した。stage-setとendlessは、成功終端（通常stageはboss撃破でclearし残機×100000点、endlessは終わらない）が違うので分けたままにした。PARSEC47とSKY GOLFも難度・courseの選択を1 variantの設定として記録している。削除した3記録は2026-11-05以前のgit履歴に残り、調査ノートの日付つきの経過にもそのパスが残る。
