---
title: "ROLLNROPE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# ROLLNROPE — mechanics record

Tap runs into the center, and holding jumps. When the rope passes a specific angle cross while in jump mode, it reduces the count and scores by height. Finishing the required count moves on to the next rope, but contact with the old rope's hitbox in the same frame also remains in the termination check.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-7aec2ab0-standard.json](web-7aec2ab0-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
