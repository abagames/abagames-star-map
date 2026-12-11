---
title: "PutiPati — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/ww/putipati.html"]
status: draft
---

# PutiPati — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. An action game of squashing balls (WonderSwan Color, held vertically). Move 2 bars on the left and right with the Y/X direction keys (pressing again accelerates), squashing balls by pinching them between the 2 bars or pressing them against walls. Squashing scores by size, and 3 of the same colour in a row gives a bonus doubling from 100 up to 1600 points. Ink from squashed balls dirties the screen, so wipe it with the A/B wiper. Squashing all balls moves to the next stage with a bonus for time left, and running out of time is game over. 16 stages in all. Read the C (the relevant parts of gamemng/ball/man/stagemng/frag/attrcmng) in the source zip (putipati1_12.zip) distributed on the official page and the distributed readme. The individual contents of the placement data of the 16 stages (stagedta.h), the details of collisions between bars and walls, drawing, and running and strategy on real WonderSwan Color hardware are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [wonderwitch-1-12-c13f2277-standard.json](wonderwitch-1-12-c13f2277-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
