---
title: "CHARGE BEAM — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games"]
status: draft
---

# CHARGE BEAM — mechanics record

The main 15 items of the fixed main are connected with types. Checked against the entry at the same commit / linked 1.1.1, and the required 15 items second-read. Detailed amounts / all spawning / rare exceptions are left for later.

The actor and target of `obj-overlap` cannot be fixed to a single entity, so they stay null with the reason written (evidence c37).

States of remaining distance counted by the amount of scrolling or movement were checked in the original sources and moved to distance of vocabulary 0.5 (the record's vocabulary version was raised to 0.5).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-ba82e694-standard.json](web-ba82e694-standard.json) | draft | Charge / firing, capacity consumption / enemy shrinking, separate coin spawning / collection and negative scoring penalty. |
