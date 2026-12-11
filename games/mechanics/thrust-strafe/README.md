---
title: "THRUST STRAFE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
---

# THRUST STRAFE — mechanics record

Rise by holding, and pressing emits a downward flame. The ship goes back and forth automatically, and losing one wing changes the physics. Contact with the body again while a wing is lost ends the game. Kills by flame score nothing, and letting a missile escape to the top gives 1 point.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-f34b456a-standard.json](web-f34b456a-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
