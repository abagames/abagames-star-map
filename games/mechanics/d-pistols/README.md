---
title: "D PISTOLS — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# D PISTOLS — mechanics record

Tap reverses the vertical movement direction and fires left and right; holding slows movement while firing periodically in four directions. Shooting lowers the multiplier, and destroying an enemy raises the multiplier before scoring. Enemies decide their direction towards the ship's current position at the centre. The destroy check takes priority over ending by contact with the ship.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-36f45131-standard.json](web-36f45131-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
