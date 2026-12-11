---
title: "ROLFRG — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# ROLFRG — mechanics record

Tap reverses the sideways movement direction, avoiding rotating green bars. Green bars periodically lengthen and move, and that period and movement speed depend on difficulty. 1 point is added every update, and contact ends the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The target of the difficulty change burst-frequency was moved from the frog's length to the interval of extending long (frog-burst-interval, a computed value), and the direction was made decrease (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-0c0f7da4-standard.json](web-0c0f7da4-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
