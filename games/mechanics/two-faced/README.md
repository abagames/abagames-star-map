---
title: "TWO FACED — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# TWO FACED — mechanics record

Tap changes the turning direction, and holding accelerates straight ahead. Boundary reflection switches between the left and right sides. Items are collected by the ship or its trail, and the game ends when the main head touches a dangerous part of the extended trail.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e795a24a-standard.json](web-e795a24a-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
