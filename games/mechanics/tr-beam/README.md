---
title: "TR BEAM — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# TR BEAM — mechanics record

Holding extends a suction line from a UFO moving automatically, collecting normal balls. Released balls gain sideways speed, and dangerous balls sent to the edges become normal balls again. Descending non-sucked balls become dangerous in the upper band. A dangerous ball touching the UFO ends the game, and pressing again resets the multiplier.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-6c9dde85-standard.json](web-6c9dde85-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
