---
title: "TT FENCE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# TT FENCE — mechanics record

Pressing places a 4-step shape whose direction is chosen automatically, and enclosing empty space not reachable from the outer edge erases the surrounding occupation, gaining score and repairing damage. Damage increases with placement, overlap and time. The number of explosion masks is not equated with the number of occupied cells erased.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-9d442c3a-standard.json](web-9d442c3a-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
