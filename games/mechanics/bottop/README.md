---
title: "BOTTOP — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# BOTTOP — mechanics record

Move two avatars, top and bottom, with the same jump state, avoiding spikes flowing in. Holding starts a jump from the ground and also weakens gravity in the air, so holding continuously jumps again at every landing. The game ends when either glyph touches a spike.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-55bd9cea-standard.json](web-55bd9cea-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
