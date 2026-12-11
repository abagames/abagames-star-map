---
title: "CLOCK TURRET — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
---

# CLOCK TURRET — mechanics record

Holding stops the clock hands and fires from both ends; releasing rotates them. Pressing reverses the next rotation direction. Destroying enemies scores and generates coins, and coins touching the hands increase the multiplier. Enemies fire fast bullets in a fixed direction after a warning, and contact with the hands ends the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-74de890d-standard.json](web-74de890d-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
