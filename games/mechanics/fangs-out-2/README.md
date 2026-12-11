---
title: "Fangs Out 2 — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/free/fo2.html"]
status: draft
---

# Fangs Out 2 — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. In 3D space combat with many allies and enemies flying, steer the craft with the mouse and fight with a short-range laser and homing weapons fired after locking on. Meeting each mission's orders (survival, destroying enemy ships, escort and so on) gives mission points, and your share by contribution from kills and survival becomes your score. Being shot down does not end it; failing the mission is game over. Read the C in the source distributed on the official page (stored files from fo2src.lzh) and the distributed readme. Reread were main in FO2MAIN.C, missionend/putdebrief/checkmissionend in FO2MM.C, hit processing in FO2WE.C, and the recording of kills / hits on ships and getmouse in FO2CR.C; the steering formulas (movecr), lock-on and convergence, the AI of allies and enemies (commouse), the composition and spawn tables per mission (makemission/appenemy), the HUD, drawing / sound, and running and strategy on real PC-98 hardware are unconfirmed. The descriptions of controls and the screen come from the distributed readme.

| Path | Status | Summary |
| --- | --- | --- |
| [pc98-78c54ec7-standard.json](pc98-78c54ec7-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
