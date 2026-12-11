---
title: "ENVIRON — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/flash/ev/"]
status: draft
---

# ENVIRON — mechanics record

The main rules of the officially listed Main.hx are connected with types; all 15 items second-read / required items confirmed. Placing polyomino walls to enclose a space makes it explode after 20 ticks, erasing surrounding blocks. Scoring is the number of enemy blocks erased × the number of enclosed cells × the bonus multiplier, halved when the left or right edge is used. The game ends when blocks reach the bottom row. MGL refers to GitHub HEAD a999653 (the existence of short-name aliases confirmed). The MGL version at SWF build time, identity with the published SWF, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [flash-9c5b5a97-standard.json](flash-9c5b5a97-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
