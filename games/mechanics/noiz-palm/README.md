---
title: "Noiz (Palm) — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/noiz.html"]
status: draft
---

# Noiz (Palm) — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. Barrage dodging played with a pen. Trace the screen with the stylus; when that segment hits a falling segment bullet, it is a miss and the same level is redone. 80 updates without being hit moves to the next level, and as levels rise the kinds of barrage change, and eventually several barrages overlap. There is no game over; the level and number of misses are saved, and players compete on the number of misses on reaching every 25 levels. Read the C (the relevant parts of gamemanager/noiz.c, and for curtainmakers the list and aimFire) in the source zip (noiz1_0.zip) distributed on the official page and the distributed readme. The individual shapes and randomness of the 24 barrage generation functions, drawing, and running and strategy on real Palm hardware are unconfirmed. resetLevel reduces prefData.lvlTime by 2, but the gotoNextLevel right after resets levelStatus.lvlTime to LEVEL_TIME(80), so a level reads as always 80 updates long.

| Path | Status | Summary |
| --- | --- | --- |
| [palm-1-0-9fb2de51-standard.json](palm-1-0-9fb2de51-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
