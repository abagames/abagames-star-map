---
title: "vader — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/pixel-art-gen"]
status: draft
---

# vader — mechanics record

The main rules of src/samples/vader.ts at the stored commit are connected with types; all 15 items second-read / required items confirmed. A turret moves with the pointer's left-right position, and shots come out automatically one at a time. Defeating vaders in formation gives points by row. Destroying a vader's bullet with a shot raises the multiplier, and that multiplier applies only to the 100 points of the ufo that occasionally crosses. Being hit or vaders coming down to the bottom ends the game. Wiping them out moves to the next stage. Based on reading the stored source. Identity with the published build, external library internals, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [web-873fb924-standard.json](web-873fb924-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
