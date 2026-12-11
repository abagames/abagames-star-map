---
title: "GRENADIER — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# GRENADIER — mechanics record

Press to come out of the hole and run; pressing while running lowers the aim, and releasing throws a grenade. Landing makes a new hole, and destroying a tank scores the current screen x. While you hide, enemies accelerate; existing bullets do not hit you, but contact with a tank ends the game.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The target of rows where difficulty increases the movement per update was moved from the position to a computed speed state representing the movement (confirmed in the original sources).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-9795d49f-standard.json](web-9795d49f-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
