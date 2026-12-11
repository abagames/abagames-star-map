---
title: "SPEARAIN — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# SPEARAIN — mechanics record

Slowing the fall by holding increases spawn density and the ship's sideways speed. Release or a low ratio threshold switches the fall ratio to the inverse sqrt. Each reversal at an edge gives 1 point; contact with a yellow $ scores the number of remaining objects and erases them all, and contact with a red spear without a $ ends the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-abd5d110-standard.json](web-abd5d110-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
