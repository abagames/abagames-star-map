---
title: "GEYSER HOP — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
---

# GEYSER HOP — mechanics record

Rise with Hold; touching a geyser top while descending gives a stomp score / rebound / pushes the ceiling back. The same object becomes harmless, and leaving without stomping loses the multiplier.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-8035cada-standard.json](web-8035cada-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
