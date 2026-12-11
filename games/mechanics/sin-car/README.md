---
title: "SIN CAR — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.kongregate.com/games/abagames/sin-car"]
status: draft
---

# SIN CAR — mechanics record

The main rules of the AS decompiled from the officially published SWF are connected with types; all 15 items second-read / required items confirmed. The car keeps swinging left and right in a sine automatically, and the mouse's up-down position changes only the speed of that swing. Slip through walls jutting out alternately from left and right by matching the phase of the swing. Points come just by advancing, and bonuses score more the more you take in a row. Hitting a wall ends the game. Read the AS decompiled from the stored officially published SWF, not the original source. The targets of expressions where the decompiler output the receiver as _temp_/§§ and of missing local variables are (unverified). The shared layer (Operation's recording / replay, Rand, drawing / sound / particles), running and strategy are unconfirmed.

The author's decision: places where decompilation cannot settle the receiver or the computation of local variables are settled with (unverified) attached, without checking against the original source or running (the author chose "1. Leave as it is" of the 3 options the agent showed: "Go ahead with 1."). The labels are not removed.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

| Path | Status | Summary |
| --- | --- | --- |
| [swf-0c487627-standard.json](swf-0c487627-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
