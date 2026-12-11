---
title: "Noiz2sa — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/windows/noiz2sa0_52.zip"]
status: draft
---

# Noiz2sa — mechanics record

Connected the main rules of the officially distributed 0.52, separating the group of normal stage 1..10 choices from endless (the 4 difficulties of endless merged into 1 variant). The second read of the original sources is not complete. Recorded erasing bullets and generating separate bonuses, increases and decreases of bonus value, extends of lives, and scene progression. All patterns / running / strategy are unconfirmed.

duration rows of the time dependencies were moved to processing order (sequence) or cycle (frequency), following their recorded descriptions.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [windows-0-52-95975914-stage-set.json](windows-0-52-95975914-stage-set.json) | draft | stage-set, main 15 items and evidence. |
| [windows-0-52-95975914-endless.json](windows-0-52-95975914-endless.json) | draft | endless (including the 4 difficulties ENDLESS/HARD/EXTREME/INSANE), main 15 items and evidence. |

All 5 variants, 75 slots in all, second-read against the original sources and required items confirmed. Repaired the initial invincibility from the old scene, the same player's target removal / re-acceptance, per-mode load slowdown / success end, and generating separate bonuses. All patterns / rare exceptions / running / strategy are unconfirmed.

## Merging the 4 difficulties of endless

On the author's remark ("They differ only in difficulty, so aren't variants unnecessary?"), the records were compared, and by the author's decision ("Go ahead with a, as recommended"), the 4 variants endless, endless-hard, endless-extreme and endless-insane were merged into one, `windows-0-52-95975914-endless`. The differences confirmed in the original sources (`stagePrm` in noiz2sa.c, `initBarrages` in barragemanager.cc, the load slowdown in foe.cc) are as follows, and the structure of actions, interactions, scoring and termination was shared.

| Difficulty | seed | Starting level | Increment | slowdown threshold |
| --- | --- | --- | --- | --- |
| ENDLESS | -3 | 5 | 0.7 | 80 |
| HARD | -1 | 10 | 1.2 | 100 |
| EXTREME | -4 | 15 | 1.8 | 120 |
| INSANE | -2 | 16 | 1.8 | None (enemies are not erased at scene transitions either) |

Difficulty is recorded as the state `endless-difficulty` (configuration), and each state's initial values were moved to notes. stage-set and endless remain separate because their success ends differ (normal stages clear on defeating the boss with lives × 100000 points; endless does not end). PARSEC47 and SKY GOLF also record the choice of difficulty / course as settings of 1 variant. The 3 removed records remain in the git history before the merge, and their paths also remain in the progress of the survey notes.
