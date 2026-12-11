---
title: "B CANNON — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# B CANNON — mechanics record

Walk around a rectangle and reverse direction with Tap. Holding stops and aims at the predicted position of a nearby ball, firing a rope from a fixed origin when the counter is 10. The rope splits a ball into 2 smaller balls, and erasing small enough balls scores according to the number of balls left. Clearing a group brings the next group.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-9cafc53a-standard.json](web-9cafc53a-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
