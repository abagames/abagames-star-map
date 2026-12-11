---
title: "UNCTRL — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# UNCTRL — mechanics record

Tap fires a single bullet; holding accelerates up and releasing accelerates down. Erasing enemy bullets doubles the multiplier, and destroying a tank gives 10× points and resets the next bullet and the multiplier. The fixed ship's danger check is the last red rect contact, and the hitbox of an already erased bullet also remains for that frame.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-071f99f5-standard.json](web-071f99f5-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
