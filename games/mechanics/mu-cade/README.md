---
title: "Mu-cade — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://abagames.sakura.ne.jp/windows/mcd0_11.zip"]
status: draft
---

# Mu-cade — mechanics record

Typed connection of the main rules of the official 0.11. Recorded tail cutting / hinge links / swapping separate TailParticles / the multiplier and scoring timing / the physics clock. The second read of the original sources is not complete.

duration rows of the time dependencies were moved to processing order (sequence) or cycle (frequency), following their recorded descriptions.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [windows-0-11-e5acd67e-standard.json](windows-0-11-e5acd67e-standard.json) | draft | The standard main 15 items and evidence. With vocabulary 0.3 decided by the author, ship-force is the state classification force of vocabulary 0.3, and required items are confirmed. |

Continued: completed the second read of all 15 Mu-cade slots against the original sources; 14 confirmed / 1 classification pending on main_state_categories physics force and the state/signal distinction. Repaired the controller firing role gate, keeping objects placed in the tail, swapping separate particles and refusing additions, the cutting clock / scoring on contact with the same bullet and collapse scoring / the ODE timeline. Candidates 242 confirmed / 81 with gaps / 193 started; actual variants 250 confirmed / 82 with gaps / 6 started; second read 332 completed / 6 not_completed. Other works are not held up by the pending classification; next is the first read of Titanion's unconnected implementation.
