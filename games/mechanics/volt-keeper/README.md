---
title: "VOLT KEEPER — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.github.io/crisp-game-lib-12-games/volt-keeper/"]
status: draft
---

# VOLT KEEPER — mechanics record

The main rules of main.js at the stored commit are connected with types; all 15 items second-read / required items confirmed. Touching flying sparks loses a life, but pressing enters the ground state for just 30 frames, absorbing sparks inside the ring into energy and points. The following 45 frames are defenceless. Energy always decreases, running out also loses a life, and anything beyond full becomes points. Sparks that passed terrain arrows and bumpers are worth more and are faster. A wave advances by time, and it ends after 17 waves. Read docs/volt-keeper/main.js at the stored commit 8c71950. The placement per terrain type (FAMILIES/buildLayout/pickFamily), the details of wall reflection and direction snapping, effects / sound, attract-mode automatic play, crisp-game-lib internals, identity with the published page, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [web-15c36d88-standard.json](web-15c36d88-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
