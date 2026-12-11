---
title: "Warp Chase Holdline — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/ai-builds-games-humans-refine"]
status: draft
---

# Warp Chase Holdline — mechanics record

The main rules of the GDScript at the stored commit are connected with types; all 15 items second-read / required items confirmed. Turn the nose, accelerating forward only while pressing and sliding by inertia. You cannot attack; making chasing enemies collide with each other defeats them, giving points and multiplier. Passing very close to an enemy gives a few points and delays the multiplier's decay. The shield blocks contact only once, and without a shield you lose a life. The screen's edges connect to the opposite side. The README (ending on a single collision, 4 kinds of enemy) and the stored implementation (lives, 11 kinds) differ. Read the GDScript under docs/games at the stored commit d4771b9. The adopted scope is the ship / contact / scoring / multiplier / lives / termination and the shared rules of enemies; the motion formulas of each of the 11 kinds of enemy and the details of wave generation, drawing / sound, Godot engine internals and the project InputMap, identity with the web build (the published build), running and strategy are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [web-c949788b-standard.json](web-c949788b-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
