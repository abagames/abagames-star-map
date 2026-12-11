---
title: "PILEUP (agentic-gamedev-games) — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
---

# PILEUP (agentic-gamedev-games) — mechanics record

PILEUP, a maze getaway from agentic-gamedev-games added to the catalog (2026). Targets the whole of core.js at the fixed commit `f30b52a` and the connection from input to step in main.js. The main rules are connected to vocabulary 0.3, and the required 15 items are confirmed by a second read against the original sources. It is a separate work that only shares its title with the 2020 crisp-game-lib [PILEUP](../pileup/README.md) (game_id `pileup`), so its game_id is separated as `pileup-getaway`.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-244cf91e-standard.json](web-244cf91e-standard.json) | draft | Police cars trace the tyre tracks the ship leaves in order (follows of vocabulary 0.3, with the trail a sequence), and cars meeting head-on or from the side at crossings and turnbacks become wrecks that pull in those behind. The nth car of a wreck is worth 100×n×zone multiplier, the quota opens the exit, and you win by advancing through the 7×7 districts by choosing exits and leaving the city. Termination by life/run/district and evidence. |

The maze shapes of each district, random distributions, rare overlaps in the same tick, running, actual play and strategy are left for later.

## Aligning classifications with precedent

Checked alongside the reclassification of PARALLAXIA, the roles of police cars, dog units and heavy vans were corrected to `enemy` and `hazard`, the same as the chaser roles of PAKU PAKU, Labyracer and HEAD RUSH (all catch the ship on contact). The nearest neighbour in the Atlas did not change, and there is no close work (the closest is Burger Stack at 0.666). This is because no work corresponds to the central rule of chasing the trail the ship has passed.
