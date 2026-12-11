---
title: "STAGE SEPARATION — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
---

# STAGE SEPARATION — mechanics record

The main 15 items of the fixed main are connected with types. Checked against the entry at the same commit / linked 1.4.0, and the required 15 items second-read. Detailed amounts / all spawning / rare exceptions are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-8a48b7c8-standard.json](web-8a48b7c8-standard.json) | draft | Stepwise consumption / recovery and flight, speed scoring and contact / failure on leaving at the bottom. |
