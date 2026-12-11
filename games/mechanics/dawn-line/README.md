---
title: "DAWN LINE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
---

# DAWN LINE — mechanics record

DAWN LINE, a night-time anti-gravity race from agentic-gamedev-games added to the catalog (2026, inferred). Targets `docs/dawn-line/sim.js` (the whole rules) at the fixed commit `48d3526` and the connection from input to `step` in `game.js`. The main rules are connected to vocabulary 0.6, and the required 15 items are confirmed by a second read against the original sources. The 3 courses are included in one variant as settings of the same rules.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-7d582986-standard.json](web-7d582986-standard.json) | draft | Speed rises with zones every 10 seconds, and the only controls are steer and airbrake. Tapping the airbrake briefly while steering starts a drift, turning deep corners that steering cannot hold. Energy decreases while below the zone's speed and increases while above it (pad boosts and so on). Walls lose energy by angle. It ends at energy 0 and completes at dawn at zone 100, with each remaining energy worth 2000 points. |

Terrain and objects by scene, the distribution of road generation, running, actual play and strategy are left for later.
