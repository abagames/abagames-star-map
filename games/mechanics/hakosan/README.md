---
title: "HAKOSAN — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/hakosan"]
status: draft
---

# HAKOSAN — mechanics record

The main TypeScript at the fixed commit is connected to a partial typed record. Connected generator/random/util and ran the slide / UNDO functions in a limited way. The second read of all 15 items and real results of the input adapter / whole generator are not complete.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-99f023af-standard.json](web-99f023af-standard.json) | draft | A partial record of main input, actions, interactions, scoring, progression and termination. Required items confirmed by completion: additionally fetched the vendor bundle at the same commit and connected the input of the UNDO/RESET buttons (press and release). Classified the stage number as level and the box's direction as orientation, and recorded the results of button operations after reaching the goal. The behaviour when the generator's fallback is disabled has not been run. |

The results and the rerun script are stored in [the limited run of slide / UNDO](../../../sources/hakosan-undo-probe.json).

All 15 items second-read, 11 confirmed, 4 with gaps. The input UI, state/space classifications and real results of the generator / operations after completion are unconfirmed.

Rereading the stored original sources filled in the items that had gaps, and all 15 items became required items confirmed (the content is in the table's summary and the r3-* evidence in the record JSON). The descriptions of gaps in the paragraph above are the earlier state.
