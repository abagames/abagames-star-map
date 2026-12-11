---
title: "DRUNK TILT — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/dt/"]
status: draft
---

# DRUNK TILT — mechanics record

The main rules of the officially listed Main.hx are connected with types; all 15 items second-read / required items confirmed. Distinguishes inertial control turning the world with left/right acceleration and 2 buttons, termination on contact with corridor walls rotating around the player's position, scoring for added rows, and the value of consecutive bonus pick-ups. MGL refers to GitHub HEAD a999653 (the existence of short-name aliases confirmed). The MGL version at SWF build time, identity with the published SWF, running and strategy are unconfirmed.

Filled in the target (the only object of the effect) of interactions whose actor and target were both null, or the actor and reason of input rows.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [flash-e52439c3-standard.json](flash-e52439c3-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
