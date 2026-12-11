---
title: "SWINGBY — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# SWINGBY — mechanics record

Holding bends the velocity direction to the right, flying under the gravity of stars. Contact with a star brings deceleration and accumulated damage, and damage recovers when you move away. The score is not cumulative distance moved but the distance from the origin assigned every frame, so returning to the origin lowers it.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-680c6baa-standard.json](web-680c6baa-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
