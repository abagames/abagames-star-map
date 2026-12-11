---
title: "L.A.2 — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/flash/la2/index.html"]
status: draft
---

# L.A.2 — mechanics record

The main rules of the source distributed on the official page are connected with types; all 15 items second-read / required items confirmed. Dodge cells that grow and shrink by the Game of Life and the bullets of turrets riding on them. Pressing Z releases a contaminated glider, and with each Life generation the contamination spreads to neighbouring cells and turrets. Contaminated cells are harmless to the ship and erase bullets. Releasing Z erases contaminated cells, turrets and bullets all at once, and the more at once, the bigger the points. Without contaminated turrets there are no points. Read the ActionScript in the source zip (la2_0_2.zip) distributed on the official page. Of the 9 kinds of barrage, Nway and the shared Barrage/BarrageState were read; how the other 8 kinds emit bullets, drawing by Background/Shape/Letter, sound, identity with the published SWF, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [flash-0-2-e2a2543c-standard.json](flash-0-2-e2a2543c-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
