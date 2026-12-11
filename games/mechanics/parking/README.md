---
title: "PARKING — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# PARKING — mechanics record

Holding turns the shared direction of all cars to the right, and getting into the parking strip gains points and increases the number of cars controlled. Collecting gold increases the multiplier. Contact with a coloured car body, or leaving at the bottom without parking, ends the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-f72e7790-standard.json](web-f72e7790-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
