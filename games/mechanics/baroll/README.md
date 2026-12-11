---
title: "BAROLL — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# BAROLL — mechanics record

Jump with Tap, and holding weakens scrolling and gravity. Landing while holding jumps again automatically. Barrels roll after falling, and contact with a glyph ends the game. While holding the distance score is 0; running after release adds sqrt(difficulty).

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-198233b8-standard.json](web-198233b8-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
