---
title: "Speed Barricade — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/piece/sbrg.html"]
status: draft
---

# Speed Barricade — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. An action game destroying enemies with extending barricades (P/ECE). Turning a motor that runs automatically 90 degrees left or right leaves its track behind as a barricade. 3 enemies also run the same way, and hitting any barricade destroys them, erasing them along with their surrounding walls, for 1 point. You can endure one crash only if your shield is full; otherwise a crash ends it. Hitting the outer edge ends it regardless of the shield. Newly appearing enemies get smarter over time. Read the P/ECE-side C (the relevant parts of gamemanager/sbrg) in the source zip (sbrg1_1.zip) distributed on the official page and the distributed readme. The details of the COM's judgement (avoidance by calcWallDist), 3D drawing, the USB-connected live camera (sbrg_live), and running and strategy on real P/ECE hardware are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [piece-1-1-78110090-standard.json](piece-1-1-78110090-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
