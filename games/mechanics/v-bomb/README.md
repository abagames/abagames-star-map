---
title: "V BOMB — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# V BOMB — mechanics record

Tap reverses the target direction of horizontal movement, avoiding enemies and explosions extending upward. Bombs dropped by enemies detonate after time passes or on contact with the explosion of a count character. Destroying enemies with explosions extends the multiplier, and the multiplier returns at the start of the next update after the old explosion array becomes empty.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-e623a5e5-standard.json](web-e623a5e5-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
