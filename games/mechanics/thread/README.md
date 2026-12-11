---
title: "thread — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/pixel-perfect-collider"]
status: draft
---

# thread — mechanics record

The main rules of src/samples/thread.ts at the stored commit are connected with types; all 15 items second-read / required items confirmed. The amount you move the pointer becomes the ship's size. The larger, the more points every frame (the square of the step), but the harder it is to pass between falling enemies. Collision is per pixel of the images. Staying still keeps you small and safe, but scores nothing. Contact ends the game. Based on reading the stored source. Identity with the published build, external library internals, running and strategy are unconfirmed.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [web-be8d555b-standard.json](web-be8d555b-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
