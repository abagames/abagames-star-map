---
title: "SCREEN — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# SCREEN — mechanics record

After firing 3 shots with the automatically turning sight, while out of bullets the movement target flips left-right every frame, and crossing the center refills and advances towards that target. The half of the screen opposite the ship is hidden, but the center line does not block bullets. Enemies are destroyed with multiplier scoring on blue rect contact, and an undestroyed enemy leaving at the bottom ends the game. Separated the destroy check from the bullet consumption after it.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-46daab79-standard.json](web-46daab79-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
