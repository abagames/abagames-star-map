---
title: "IMBALL — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/one-button-for-all"]
status: draft
---

# IMBALL — mechanics record

Tap reverses the ball's horizontal speed; switching to the pressed state makes it 4× as fast, and releasing makes it 1/4. The racket moves back and forth automatically, and the ball bouncing returns the multiplier to 1. Breaking a Block scores with the old multiplier and increases the multiplier, and the ball leaving at the bottom or wall contact with the racket ends the game.

The main rules of the fixed main / TS / local ob helpers are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-5a1c4acd-standard.json](web-5a1c4acd-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
