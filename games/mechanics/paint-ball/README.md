---
title: "PAINT BALL — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
---

# PAINT BALL — mechanics record

Throw yellow balls with the timing of the back-and-forth aim, painting the board to slow the incoming blue balls. Overwriting blue paint and contact with balls increase the multiplier, and returning to the edge and throwing reset it. The display of the waiting ball is also used for contact checks with blue balls. A blue ball leaving at the bottom ends the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-431f9e95-standard.json](web-431f9e95-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
