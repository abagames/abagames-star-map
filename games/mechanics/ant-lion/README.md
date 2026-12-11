---
title: "ANT LION — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# ANT LION — mechanics record

Avoid the danger in the center while changing the turning direction by holding. Touching a bar boards it, climbing outward regardless of input, but the bar's inward movement also speeds up. Boarding scores and raises the multiplier by 2, and the bar disappearing lowers the multiplier.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-eacbe24a-standard.json](web-eacbe24a-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
