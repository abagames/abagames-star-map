---
title: "piyopoyon — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/jsgame256", "https://github.com/abagames/jsgame256/blob/f75cdd083296d06810a994a3954648a55cae6d47/docs/piyopoyon.html"]
status: draft
---

# piyopoyon — mechanics record

Read the TS at the fixed commit and the HTML for individual distribution. Connected the main rules of [the survey notes](../stage1-survey-notes.json) to typed effects, states and scoring events. Second-read all 15 required slots against the original sources and recorded gaps such as the end scope of boundaries, timing and reset. Carrying out the second read is kept apart from required items being confirmed; the Atlas profile is not established. Actual play and running the pixel renderer are not surveyed.

## On retrying on collision (the author's statement)

> Retrying is not a feature of the game; it is unavoidable because of the constraint of implementing in 256 characters or less
>
> — The author's direct statement (about the jsgame256 works, during the checks of Atlas trial 3)

The record keeps, as implemented, the processing that resets the score and the frame counter `T` on collision. This processing is not designed play but an implementation result of the character limit. Whether comparisons and analyses treat it as a feature of the work is to be judged in the light of the statement above. In the Atlas, the tokens made from this processing were removed from comparison (the author's decision; [the Atlas trial 3 report](../../../notes/history/atlas-plan-and-trials.md#trial-3-reflecting-the-decisions)).

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [piyopoyon-web-f75cdd0-standard.json](piyopoyon-web-f75cdd0-standard.json) | draft | A partial record in 17 sections. Input, main actions, interactions, scoring/reset and evidence, with pending classifications and unconnected items. Required items confirmed by completion: classified the boundaries (bounded/wrap), no timing dependence, the obstacles' speed increase as increase, and the reset at T=0 as a penalty that continues the run. |
