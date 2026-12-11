---
title: "BOARDING — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# BOARDING — mechanics record

The first release enables spawning, holding sends passengers, and later releases flip the type. The number of times passing reflectors becomes the score and recovery at the correct gate; a wrong gate brings a penalty and the gates rising. The game ends when the gates reach the top.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-53df9bbb-standard.json](web-53df9bbb-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
