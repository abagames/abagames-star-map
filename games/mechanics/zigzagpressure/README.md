---
title: "Zig-Zag Pressure — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-12-games"]
status: draft
---

# Zig-Zag Pressure — mechanics record

Tap reverses the vertical direction, bouncing off walls for multiplier scoring. Contact with a wall's body or leaving sideways loses a spare life, and the body at the old position while invincible erases walls. Lives are replenished at score thresholds.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-b3bcae78-standard.json](web-b3bcae78-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |

The adopted engine is the stored SHA256 dcd691df35c1b1ad7fdef449aa8f9b6bd8fc189ba39db782138df034d4ebcb63. It connects from the entry at the same commit to the local docs/bundle.js. Actual play has not been carried out.
