---
title: "ELECTRON STREAM — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
---

# ELECTRON STREAM — mechanics record

Move right while accelerating up when holding and down when not. Contact with lines joining backflow points scores every frame, and warping at the right edge increases the multiplier. Contact with a backflow point lowers the multiplier and body length, ending the game below length 3. The purple blinking is not invincibility.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-d60f5cff-standard.json](web-d60f5cff-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
