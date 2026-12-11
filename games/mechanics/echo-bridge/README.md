---
title: "Echo Bridge — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/claude-one-button-game-creation"]
status: draft
---

# Echo Bridge — mechanics record

The main 15 items of the fixed main are connected with types. Checked against the entry at the same commit / linked 1.4.0, and the required 15 items second-read. Detailed amounts / all spawning / rare exceptions are left for later.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-a89b3671-standard.json](web-a89b3671-standard.json) | draft | Material consumption / generating separate bridges, multiplier by remaining bridges / consumption on completion and references. |
