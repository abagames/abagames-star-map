---
title: "TOBITARO — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/tobitaro"]
status: draft
---

# TOBITARO — mechanics record

Pressing reverses the automatic sideways walk, and releasing while grounded jumps. Consecutive item collection increases the score amount, and at a score threshold a life item comes out of the next sideways hazard. Being hit consumes a spare life, and without spares it ends after falling. The first release is consumed.

The main rules of the game module in the fixed bundle and the adopted util helpers are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-0150ee4a-standard.json](web-0150ee4a-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
