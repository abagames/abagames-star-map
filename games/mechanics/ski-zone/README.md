---
title: "SKI ZONE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/petit-game-lib"]
status: draft
---

# SKI ZONE — mechanics record

The main rules of the game module in the bundle at the stored commit are connected with types; all 15 items second-read / required items confirmed. Keep riding the horizontal line of gates (I-----I) flowing up from below, and points come the whole time you ride, with the points per frame also increasing. Leaving the line halves the points step by step. Touching the pillars at either end ends the game. The higher the score, the faster it gets. Read, of the built bundle (minified) at the stored commit, the game module "ZCfc". Variable names are abbreviated. The internals of petit-game-lib's shared modules for input / terminal / drawing / sound, identity with the published build, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [web-0a3c17eb-standard.json](web-0a3c17eb-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
