---
title: "boxinbox — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["http://wa.zozuar.org/code.php?c=2D7T"]
status: draft
---

# boxinbox — mechanics record

The main rules of the AS3 embedded in the stored page are connected with types; all 15 items second-read / required items confirmed. Let the player in a box fall by gravity and guide it to the goal. Inside the player is the next box, and the same mouse moves all boxes at once. The closer to the goal, the more it zooms in. Solving all 13 ends the game, and there is no failure. The score increases in proportion to elapsed time. Uses the AS3 listing embedded in the stored page of the wonderfl post (wa.zozuar.org). Identity with the SWF at the time of posting, running and strategy are unconfirmed.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [flash-7073f21d-standard.json](flash-7073f21d-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
