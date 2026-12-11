---
title: "JUMPINBOX — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
---

# JUMPINBOX — mechanics record

Jump in line with the back-and-forth aiming when stopped at a wall, collecting gold with the trail left behind. The trail can also collect red dangerous objects. Missed gold comes back red as the same object, and contact with the ship without a trail ends the game. Each jump halves the multiplier.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-abde03cb-standard.json](web-abde03cb-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
