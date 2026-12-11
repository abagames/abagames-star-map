---
title: "Noiz (WonderSwan) — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/ww/noiz.html"]
status: draft
---

# Noiz (WonderSwan) — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. Barrage dodging (WonderSwan, held vertically). Move a rotating marker with the X/Y direction keys, and pressing both at once accelerates in that direction. When a segment of the marker's trail hits a falling segment bullet, it is a miss and the same level is redone. Dodging for 80 updates moves to the next level. There is no game over; the same barrage combinations as the Palm version continue, and players compete on the number of misses on reaching every 25 levels. Read the C (the relevant parts of gamemanager/noiz.c/titlemanager) in the source zip (noiz_ws0_62.zip) distributed on the official page and the distributed readme. Confirmed by diff that the table of barrage kinds and the next-level rules are written the same as in the Palm version (noiz1_0.zip). Each barrage's shape and randomness, drawing, and running and strategy on real WonderSwan hardware are unconfirmed. The subtraction of lvlTime in resetLevel reads, as in the Palm version, as returning to 80 by the gotoNextLevel right after.

| Path | Status | Summary |
| --- | --- | --- |
| [wonderwitch-0-62-a091ccc4-standard.json](wonderwitch-0-62-a091ccc4-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
