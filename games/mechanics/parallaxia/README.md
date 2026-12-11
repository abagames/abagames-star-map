---
title: "PARALLAXIA — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/agentic-gamedev-games"]
status: draft
---

# PARALLAXIA — mechanics record

PARALLAXIA, a vertical-scrolling barrage shooter from agentic-gamedev-games added to the catalog (2026). Targets the main files of src/sim at the fixed commit `f30b52a` and the connection from input to stepSim in src/main.js. The main rules are connected to vocabulary 0.3, and the required 15 items are confirmed by a second read against the original sources. The README calls it a modern remake of PARSEC47 (2003), but it is recorded as a separate work with different rules and is not merged with the record of [PARSEC47](../parsec47/README.md). The 3 modes (CLOSE, CHAIN, GRAZE) are treated as settings of the same variant.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-de55229d-standard.json](web-de55229d-standard.json) | draft | Movement, wide shots (up to 4 on screen), lock by keeping pressed (up to 4) and the homing laser on release. Enemy bullets become dangerous after seeds riding on enemies for 24 frames, and the carriers split off. Per-mode multipliers (CLOSE by distance, CHAIN by consecutive wipe-outs of formations, GRAZE by grazing, 1–16×), the boss's wings and body, ground objects worth only points, endless SECTORs and per-loop rank. |

The trajectories of the 22 flight patterns, 8 middle-sized and 7 large enemies, all basic barrage forms and splits, random distributions, running, actual play and strategy are left for later.

## Aligning classifications with precedent

Investigating the author's question ("I made it as a remake of Parsec47; isn't the distance not that close?"), the classifications of this record were found to differ from the existing barrage shooter records. By the author's decision ("Go ahead with the proposal"), arrow / d-pad input was corrected to `discrete_direction`, enemy bullets to `projectile` and `hazard`, shots and the laser to `projectile` and `weapon`, and the action of firing the laser to `release` (the same as PARSEC47's LOCK). The reading of the rules was not changed. In the Atlas, the distance to PARSEC47 (LOCK) went from 0.647 to 0.599, becoming the nearest neighbour. The remaining differences come from the rules changed in the remake, such as removing items, merging shots and lock, per-mode multipliers, ground objects, the screen shifting sideways, and endless SECTORs.
