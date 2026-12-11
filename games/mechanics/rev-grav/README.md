---
title: "REV GRAV — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.kongregate.com/games/abagames/rev-grav"]
status: draft
---

# REV GRAV — mechanics record

The main rules of the AS decompiled from the officially published SWF are connected with types; all 15 items second-read / required items confirmed. You advance right automatically. Jumps can be used twice before landing and gravity reversal once; going back and forth between floor and ceiling while avoiding needles, balls and holes, collecting all the gold advances to the next stage. Stages are generated from their numbers; at generation, obstacles where an automatic trial run passed are removed, and gold is placed along its trajectory. There is no score; the stage reached is saved. Read the AS decompiled from the stored officially published SWF, not the original source. The targets of expressions where the decompiler output the receiver as _temp_/§§ are (unverified). MGL internals (drawing / sound / particles, the meaning of the range arguments of A.scs), running and strategy are unconfirmed.

The author's decision: places where decompilation cannot settle the receiver or the computation of local variables are settled with (unverified) attached, without checking against the original source or running (the author chose "1. Leave as it is" of the 3 options the agent showed: "Go ahead with 1."). The labels are not removed.

| Path | Status | Summary |
| --- | --- | --- |
| [swf-84025757-standard.json](swf-84025757-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
