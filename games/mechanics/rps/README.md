---
title: "RPS — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# RPS — mechanics record

Each press moves to the lane on the right, and the kind of hand also cycles. The automatically rising target position is matched with enemies in the same lane; a win scores and removes the enemy in the next frame, a draw pushes back, and a loss resets the multiplier and temporarily disables control. Enemies leaving at the bottom cause termination. Separated the display position from the target position for the match.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-8170cb77-standard.json](web-8170cb77-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
