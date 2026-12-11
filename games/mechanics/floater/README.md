---
title: "FLOATER — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# FLOATER — mechanics record

Ride floors and jump with Tap according to the floor's vertical speed. Holding slows falling in the air. After a jump the floor turns an inactive colour, but the choice of boarding is a search over all floors' x after blue contact, so the stored reference and the selection condition are distinguished.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-39302942-standard.json](web-39302942-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
