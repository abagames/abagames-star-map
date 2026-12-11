---
title: "DARK SORT — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
---

# DARK SORT — mechanics record

A gate moving back and forth automatically becomes light while held and dark while not held, collecting falling orbs of the same brightness. A matching collection first increases the combo and then scores; a mismatched contact ends the game, and a miss resets the combo to 0 and continues.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-f51c267e-standard.json](web-f51c267e-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |

Against a view radius of 55, the contact area is dy 23..28 / abs(dx)<14, so all of it is within view. That the check branch does not refer to the view condition does not mean that contact outside the view actually happens. The adopted engine is the 1.5.0 bytes resolved / stored at fetch time from @latest of the revised entry. The latest at the time of publication and actual play are unconfirmed.
