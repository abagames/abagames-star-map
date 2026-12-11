---
title: "zyoukuu — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/zyoukuu"]
status: draft
---

# zyoukuu — mechanics record

The main rules of the Haxe source at the stored commit are connected with types; all 15 items second-read / required items confirmed. You are carried from the depth towards you through a space with obstacles in 2 layers, top and bottom, and move between the upper and lower layers with the button to avoid them. While moving between layers you cannot be hit. Bonuses score more the more you take in a row, and missing one resets it. The game ends if there is a block where you arrive in a layer. Read the Haxe source at the stored commit. The internals of Random/Away3D/three.js/NME, the range of random numbers, identity with the published builds (Flash/HTML5), running and strategy are unconfirmed.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [haxe-beb904a0-standard.json](haxe-beb904a0-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
