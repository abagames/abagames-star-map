---
title: "DOCKING — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/simple-game-actor"]
status: draft
---

# DOCKING — mechanics record

The main rules of src/samples/docking/index.ts at the stored commit are connected with types; all 15 items second-read / required items confirmed. Dock a ship pulled towards the pointer, while drifting in the wind, by laying it over the centre of a slightly larger ship waiting below. Success scores the remaining fuel × size, and you then control that larger ship to dock with the next. Touching off-centre, running out of fuel or leaving the area ends the game. Based on reading the stored source. Identity with the published build, external library internals, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [web-7291c831-standard.json](web-7291c831-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
