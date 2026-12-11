---
title: "SWATH — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
---

# SWATH — mechanics record

SWATH, a top-down arena shooter from agentic-gamedev-games added to the catalog (2026, inferred). Targets `docs/swath/core.js` (the whole rules) at the fixed commit `48d3526` and the connection from input to `step` in `main.js`. The main rules are connected to vocabulary 0.6, and the required 15 items are confirmed by a second read against the original sources. The 42 ships, levels 0–5, and continuing after clear are included in one variant as settings of the same rules.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-1f7ff56b-standard.json](web-1f7ff56b-standard.json) | draft | The ship only moves, and weapons aim and fire automatically. Shards dropped by defeated enemies disappear after 3.5 seconds, and taking one gives 1 coin and multiplier +1. When the multiplier passes the gauge, overdrive raises the fire rate, and being hit loses hull and half the multiplier. 20 waves of fixed length (the last a boss); in the shop between waves you buy weapons, items and family parts to build your loadout. Coins left at the end of the run are worth 10000 points each. |

The individual traits of the 42 ships and effects of the 64 items, 22 weapons and 5 families, random distributions, running, actual play and strategy are left for later.
