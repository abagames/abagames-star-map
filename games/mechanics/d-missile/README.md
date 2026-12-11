---
title: "D MISSILE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# D MISSILE — mechanics record

Short presses / releases launch up to 3 ships, and holding turns all ships. Enemies split and stop their parent, and only the first child inherits the parent's ID. Separated cleanup on destroying the same ID from failure at the bottom, and also recorded the blue check of the waiting launch pad.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-07a07b32-standard.json](web-07a07b32-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
