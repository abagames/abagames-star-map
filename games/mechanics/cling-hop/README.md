---
title: "CLING HOP — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
---

# CLING HOP — mechanics record

Flap with Tap, and cling to a platform when close to it while falling. While clinging the score continues; taking another platform scores the number of obstacles. Contact in the air destroys the target; contact while clinging and leaving at the bottom end the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-77b733cd-standard.json](web-77b733cd-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
