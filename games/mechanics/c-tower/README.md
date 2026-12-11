---
title: "C TOWER — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# C TOWER — mechanics record

Holding raises the speed of climbing the tower, and collecting bonus walls increases the multiplier of the climbing score. Hitting a normal barrier reverses the turning direction and pushes you down the screen. Bonus walls stay as floating objects after collection but lose their collection function.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-d0591d56-standard.json](web-d0591d56-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
