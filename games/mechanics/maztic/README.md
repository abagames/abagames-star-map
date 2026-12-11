---
title: "MAZTIC — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/petit-game-lib"]
status: draft
---

# MAZTIC — mechanics record

Checked the main TypeScript at the fixed commit against the 6 shared dependencies, and second-read all 15 items of the normal-control version. 12 items confirmed, 3 with gaps.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c50f115d-standard.json](web-c50f115d-standard.json) | draft | All 15 items of the normal-control version second-read, 12 confirmed, 3 with gaps. Required items confirmed by completion: confirmed the return of beforeHit and rechecking, and the sequential checks between balls, and classified direction orientation, board configuration, level, and screen state mode (vocabulary 0.2), and the difficulty of level-dependent draws as increase. |

Keyboard/pointer presses combine into a simultaneous tile switch, but hold retry refers only to the pointer. Balls move automatically on the grid, and at time 0 the goal positions of all balls are judged. Tile switches / soft wall removal are kept within the same level and restored on retry. The generator's candidate evaluation is not read as scoring or a guarantee of solvability. Completing the direction / board / level classifications, difficulty target, and the important effect of wall beforeHit remain.

## The automatic answer mode of URL a (not made a variant)

With the query key a, the first level automatically replays the operation sequence (the solution) the generator recorded when it made the level. During replay the player's presses have no effect, and normal control returns at the next level. It is a display of the solution, not rules the player plays, so it is not made a variant. It was recorded as a separate variant (`web-c50f115d-answer`) but removed after the author pointed this out. This aligns with the handling of not including demo AI, debug and test settings of other works in variants.
