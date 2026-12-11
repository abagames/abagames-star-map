---
title: "BOMB UP — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# BOMB UP — mechanics record

Pressing throws a bomb, and the next press detonates it, moving by the recoil. Rocks touched by the explosion ring are converted to score, and even if a rock and the ship touch at the same time, erasing by explosion takes priority. The explosion stays at its screen position and is overwritten by the next explosion.

The main rules of the fixed main / shared entry / specified engine are connected. The common 15 items second-read and required items confirmed. Detailed amounts, all spawning, rare exceptions and actual play are left for later.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-377a7493-standard.json](web-377a7493-standard.json) | draft | Main operations, states, interactions, consumption, scoring, progression, termination and evidence. |
