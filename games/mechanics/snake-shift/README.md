---
title: "SNAKE SHIFT — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/snake-shift"]
status: draft
---

# SNAKE SHIFT — mechanics record

The main rules of src/client/index.ts at the stored commit are connected with types; all 15 items second-read. A snake game on a character screen. Entering a direction once moves all the way until hitting a wall or your own body, or lining up in the same row / column as an item. Taking an item scores and extends the body. An item's points pile up with each take and decrease over time. Hitting a wall or the body does not kill you; the game ends when all 4 directions around the head are blocked. The value type of the body's ordered array cannot be expressed in the current vocabulary, leaving 1 item with a gap. Based on reading the stored source. Identity with the published build, external library internals, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [web-8339a13a-standard.json](web-8339a13a-standard.json) | draft | Main 15 items second-read, with slots having gaps. With vocabulary 0.3 decided by the author, the row of the body is represented by value_type sequence of vocabulary 0.3, and required items are confirmed. |

[Up to the index](../README.md)
