---
title: "TILTED — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# TILTED — mechanics record

Walk automatically along support rods, and jump with Tap. Taps in the air get weaker with the count and also reverse direction. Ball contact increases downward speed, and while riding it also destroys the support rod. Progress upward is the scroll score, and leaving at the bottom ends the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-3f81b079-standard.json](web-3f81b079-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
