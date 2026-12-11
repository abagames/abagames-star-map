---
title: "rowcov — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/rowcov"]
status: draft
---

# rowcov — mechanics record

The main rules of the Haxe source at the stored commit are connected with types; all 15 items second-read / required items confirmed. Advance automatically through square openings continuing into the depth, accelerating the viewpoint up, down, left and right by the mouse position to pass inside the openings. Going outside pushes you back and reduces the shield, which recovers little by little. Points come every update according to forward speed. Running out of shield ends the game. Read the Haxe source at the stored commit. The internals of Random/Away3D/three.js/NME, the range of random numbers, identity with the published builds (Flash/HTML5), running and strategy are unconfirmed.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [haxe-5b2c5e76-standard.json](haxe-5b2c5e76-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
