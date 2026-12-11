---
title: "JUJUMP — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# JUJUMP — mechanics record

Each Tap reverses the horizontal direction and jumps, and repeated tapping in the air decays the jump power. Contact with the floor corrects the position upward and restores speed and jump power. Holding weakens gravity, and the scroll amount is the score.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-fb277a1d-standard.json](web-fb277a1d-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
