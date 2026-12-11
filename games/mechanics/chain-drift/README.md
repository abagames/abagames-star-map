---
title: "CHAIN DRIFT — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.github.io/crisp-game-lib-12-games/chain-drift/"]
status: draft
---

# CHAIN DRIFT — mechanics record

The main rules of main.js at the stored commit are connected with types; all 15 items second-read / required items confirmed. You cannot shoot; you push drifting harmless mines. A pushed mine flies and explodes when it hits a wall or another mine, and mines caught in it fly one after another in a chain. Each explosion you cause raises the multiplier. Holding too many mines makes them all explode by themselves. Your own chain's explosions can hit you too. Exploding the set number clears the round, and it ends after 18 rounds. Read docs/chain-drift/main.js at the stored commit 8c71950. The adopted scope is the ship / mines / blasts / scavengers / overload / scoring / round progression; the internal formulas of lodestones (gathering mines and bending their paths) and capacitors (absorbing explosions and returning them late), the release condition of shoverSafe, sound / drawing, attract-mode automatic play, name entry, checks against the bundled design documents, crisp-game-lib internals, identity with the published page, running and strategy are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [web-1460a569-standard.json](web-1460a569-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
