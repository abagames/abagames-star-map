---
title: "Polarity Lasso Chain — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/ai-builds-games-humans-refine"]
status: draft
---

# Polarity Lasso Chain — mechanics record

The main rules of the GDScript at the stored commit are connected with types; all 15 items second-read. The ship circles a circumference automatically. Each press places a beacon at that spot and at the same time reverses the turning direction. Placing a new one near an old beacon closes a polygon, capturing the sparks inside for points. A closed ring remains for 2.2 seconds, and sparks entering later extend the combo. Touching a red active spark ends the game. The more you press, the more sparks increase. The value type of the beacons' ordered array cannot be expressed in the current vocabulary, leaving 1 item with a gap. Read the GDScript under docs/games at the stored commit d4771b9. Drawing / sound / HUD / metrics, Godot engine internals (including Geometry2D's polygon checks), identity with the web build (the published build), running and strategy are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [web-f407d303-standard.json](web-f407d303-standard.json) | draft | Main 15 items second-read, with slots having gaps. With vocabulary 0.3 decided by the author, the row of beacons is represented by value_type sequence of vocabulary 0.3, and required items are confirmed. |

[Up to the index](../README.md)
