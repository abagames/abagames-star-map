---
title: "VISITAN — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.kongregate.com/games/abagames/visitan"]
status: draft
---

# VISITAN — mechanics record

The main rules of the AS decompiled from the officially published SWF are connected with types; all 15 items second-read / required items confirmed. The ship follows the mouse position directly and keeps firing automatically, and clicking switches the firing direction left or right. Each hit on an enemy releases a green bonus, which turns nearby enemy bullets into bonuses, and that chains. Bonuses are drawn in when you approach, and the larger they are when taken, the higher the points, also restoring a little shield. Only bonuses give score. Running out of shield to bullets or rocks ends the game. Read the AS decompiled from the stored officially published SWF, not the original source. Places where the decompiler dropped the computation of local variables (the ship's firing angle tilt, the spread of sub shots, the base values of enemy strength per phase, and so on) are (unverified). The adopted scope is the ship / shots / bullets / bonuses / rocks / phase progression; the contents of enemy movement and barrage generation (ZakoSpec/ZakoMove/TurretSpec/Barrage), the shared layer, drawing / sound, running and strategy are unconfirmed.

The author's decision: places where decompilation cannot settle the receiver or the computation of local variables are settled with (unverified) attached, without checking against the original source or running (the author chose "1. Leave as it is" of the 3 options the agent showed: "Go ahead with 1."). The labels are not removed.

| Path | Status | Summary |
| --- | --- | --- |
| [swf-30679fa8-standard.json](swf-30679fa8-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
