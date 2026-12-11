---
title: "GearToyGear — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/xna/gtg/index_e.html"]
status: draft
---

# GearToyGear — mechanics record

The main rules of the source distributed on the official page are connected with types; all 15 items second-read / required items confirmed. A 3D shooter advancing deep into a tube. The ship fires automatically, and the player moves across the cross-section to dodge. Holding the right trigger speeds up the whole world, and the score multiplier rises with that speed (33× at speed 2). Being hit loses a spare and returns the speed to 1. The composition changes every 300 frames, and a boss appears every 7 sections. Read the C# in the source zip (GearToyGear0_1.zip) distributed on the official page. The adopted scope is the ship / speed / score multiplier / stage progression / misses; the movement and weapons of enemies and middle-sized enemies (Enemy/EnemyMotion/MiddleEnemy/Turret), the contact formulas of bullets, lasers and pillars, the details of the Pad's key assignments, drawing / sound, identity with the distributed binary, running and strategy are unconfirmed. The defeat points of enemies (enemies 100, middle-sized 1000) and misses by bullets / lasers / pillars come from earlier reading; this time only the callees (AddScore/Player.Destroy) were reread.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [xna-0-1-df92956d-standard.json](xna-0-1-df92956d-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
