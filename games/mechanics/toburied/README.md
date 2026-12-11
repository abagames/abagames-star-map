---
title: "TOBURIED — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/tobitaro"]
status: draft
---

# TOBURIED — mechanics record

Checked the main TypeScript at the fixed commit against the actor/terminal/common/input/random dependencies, and second-read all 15 items. 12 items confirmed, 3 with gaps. Not treated as stage 1 complete.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c3957e1f-standard.json](web-c3957e1f-standard.json) | draft | A partial record of main input, actions, interactions, scoring, progression and termination. Required items confirmed by completion: classified the extend request flag as mode, the trail of gold as movement_trace, and dug walls as terrain_change. Recorded from the code the order of contacts and the checks that continue after a fatal hit (several enemies, hearts). |

The multiplier becomes 0 on moving to anything other than gold, and returns to 1 when the timer expires. Recovery requests are consumed even at full life. The typed connection of state classifications and the keeping scope of terrain / gold, and the real results of simultaneous processing after a fatal hit, remain as gaps.

Rereading the stored original sources filled in the items that had gaps, and all 15 items became required items confirmed (the content is in the table's summary and the r3-* evidence in the record JSON). The descriptions of gaps in the paragraph above are the earlier state.
