---
title: "YOU HAVE ONE SHOT — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.kongregate.com/games/abagames/you-have-one-shot"]
status: draft
---

# YOU HAVE ONE SHOT — mechanics record

The main rules of the AS decompiled from the officially published SWF are connected with types; all 15 items second-read / required items confirmed. Move left and right, and fire only 1 shot per stage. The shot pierces enemies and passes upward, and meanwhile enemies almost stop. If enemies remain when it leaves the screen it is failure; if all have disappeared, you go to the next stage. Enemies move along the same trajectory with different phases, so wait for the moment they line up vertically and fire. Until firing, dodge enemy bullets. There is no score; the stage reached is saved. Read the AS decompiled from the stored officially published SWF, not the original source. The targets of expressions where the decompiler output the receiver as _temp_/§§ are (unverified). MGL internals (drawing / sound / particles, the meaning of the range arguments of A.scs), running and strategy are unconfirmed.

The author's decision: places where decompilation cannot settle the receiver or the computation of local variables are settled with (unverified) attached, without checking against the original source or running (the author chose "1. Leave as it is" of the 3 options the agent showed: "Go ahead with 1."). The labels are not removed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [swf-f514c28a-standard.json](swf-f514c28a-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
