---
title: "Chain Circuit Vault — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/ai-builds-games-humans-refine"]
status: draft
---

# Chain Circuit Vault — mechanics record

The main rules of the GDScript at the stored commit are connected with types; all 15 items second-read. Moving on the grid extends a cable behind you. Releasing all direction keys sends a pulse forward; passing through a rune strengthens it, and it purifies the contamination ahead (points rise with each one). Hitting your own cable with a strengthened pulse lights up the whole cable and purifies the surroundings at once, but the cable returns to the shortest. Contamination spreads with time and cable length, and the game ends when you step on it or 80% of the board is covered. The value type of the cable's ordered array cannot be expressed in the current vocabulary, leaving 1 item with a gap. Read the GDScript under docs/games at the stored commit d4771b9. Drawing / sound / HUD / metrics, Godot engine internals, identity with the web build (the published build), running and strategy are unconfirmed.

Filled in the target (the only object of the effect) of interactions whose actor and target were both null, or the actor and reason of input rows.

| Path | Status | Summary |
| --- | --- | --- |
| [web-e7fb1592-standard.json](web-e7fb1592-standard.json) | draft | Main 15 items second-read, with slots having gaps. With vocabulary 0.3 decided by the author, the cable's sequence of cells is represented by value_type sequence of vocabulary 0.3, and required items are confirmed. |

[Up to the index](../README.md)
