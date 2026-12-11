---
title: "METEO PLANET — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
---

# METEO PLANET — mechanics record

Pressing adds a target advancing 90 degrees around the planet, collecting yellow rewards while dodging meteors. The ship's screen position is fixed and the world rotates. The size of a reward is the score as it is, and meteors falling into the center just disappear without ending the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-bd319692-standard.json](web-bd319692-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
