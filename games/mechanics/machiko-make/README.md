---
title: "Machiko Make — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/mckm.html"]
status: draft
---

# Machiko Make — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. Balls are tied by strings to a point moved with the stylus. Swing the balls around by circling, winding the strings around the point. When all balls finish winding at once, that counts as 1, and the strings come apart. Balls increase every 3 times (up to 4), it ends after 10 windings, and the time taken decides the grade. There is no failure. Read the C (the relevant parts of gamemanager/mckm.h) in the source zip (mckm0_1.zip) distributed on the official page and the distributed readme. The numerical details of springs, air resistance and collisions between balls, the names of the grades (resource strings), drawing, and running and strategy on real Palm hardware are unconfirmed. Elapsed time is the number of updates every 5 ticks × 5, and the display treats it as 1/100 seconds.

| Path | Status | Summary |
| --- | --- | --- |
| [palm-0-1-b7578fc0-standard.json](palm-0-1-b7578fc0-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
