---
title: "GHOST HOP — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
---

# GHOST HOP — mechanics record

Jump in turn across 5 moving landing spots with Tap. Only during a jump does contact with a bullet end the game; landing adds the old multiplier's worth and doubles the multiplier. The multiplier also decays while waiting.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-a0912063-standard.json](web-a0912063-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
