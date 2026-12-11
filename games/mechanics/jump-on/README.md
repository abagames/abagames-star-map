---
title: "JUMP ON — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# JUMP ON — mechanics record

Walk automatically into holes, and holding while moving up or down jumps out onto the floor. Collecting the dots left by walking enemies extends the multiplier, but each time an enemy comes back from a hole the multiplier returns to 1. Distinguished the stored references to holes from contact checks limited to the walking drawing.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c3649098-standard.json](web-c3649098-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
