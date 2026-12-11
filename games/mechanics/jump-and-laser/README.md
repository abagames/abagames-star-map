---
title: "JUMP AND LASER — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/rewinders"]
status: draft
---

# JUMP AND LASER — mechanics record

A work in the rewinders repository (stored commit 483c47a). In the 2 rewinders works, failing stops on the spot, and you can retry by rewinding time only while pressing. Rewinding also brings the score back, and leaving it unpressed for 300 ticks ends the game. Read src/jumpandlaser/main.ts at the stored commit and the parts of the bundled crisp-game-lib involved in rewinding (frameState/rewind/updateRewind, replay.ts). The internals of collision by drawing colour, sound, and identity with the published build (under build/), running and strategy are unconfirmed.

Formerly recorded as 1 work with 2 variants of rewinders, it was split into separate works by the author's decision (the other is [BOMB RAIN](../bomb-rain/README.md)). In the ledger, one candidate of the rewinders repository points to both records.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [web-4610a511-standard.json](web-4610a511-standard.json) | draft | JUMP AND LASER. Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
