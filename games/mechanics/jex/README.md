---
title: "JEX — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/moonrit"]
status: draft
---

# JEX — mechanics record

The main rules of the game module in the bundle at the stored commit are connected with types; all 15 items second-read / required items confirmed. On a 16×16 LED matrix, move left and right and jump over flowing ground. Pressing down self-destructs and bounces you up, and the more meteors caught in the explosion detonate in a chain, the higher the points. But the explosion also erases the ground at your feet. Meteors falling onto the ground also wear it away. Falling to the bottom ends the game. Self-destruction is once per landing. Read, of the built bundle (minified) at the stored commit, the game module "ZCfc" and the shared module "Cmo+" (scene/score). Variable names are abbreviated. The shared module internals including the LED matrix's colour indices and drawing priorities, identity with the published build, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [web-015bc0ae-standard.json](web-015bc0ae-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
