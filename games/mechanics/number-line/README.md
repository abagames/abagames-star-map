---
title: "NUMBER LINE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# NUMBER LINE — mechanics record

Pressing chooses the numbers within range in both rows, gathers them to the center, and reflects the difference in the score and the row spacing. The implementation's operand is the remaining value drawn last in each row, not always the mathematical sum of all chosen numbers. The chosen numbers remain after settlement until the next cleanup, and the game ends when the two rows cross.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e61bf1b0-standard.json](web-e61bf1b0-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
