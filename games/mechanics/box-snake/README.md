---
title: "BOX SNAKE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
---

# BOX SNAKE — mechanics record

Holding extends a snake along the inside of the box, and releasing lets the tail catch up. Turrets on the snake fire automatically, and the score for destroying enemy balls rises with length and multiplier. Contact with an enemy ball ends the game unless the ball is hit by a bullet and disappears at the same time.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-ffe38f41-standard.json](web-ffe38f41-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
