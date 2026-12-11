---
title: "ROLL HOLD — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
---

# ROLL HOLD — mechanics record

Holding fixes the turret angle and fires rapidly; releasing turns it. Each press reverses the next turning direction. The reward for destroying enemies decreases over time, but direct contact with the turret and defending against enemy bullets are 10 points. Turret defence is checked before ship contact.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-58bae55d-standard.json](web-58bae55d-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
