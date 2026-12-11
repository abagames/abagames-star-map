---
title: "fukuro — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/piece/fukuro.html"]
status: draft
---

# fukuro — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. An action game of being ganged up on (P/ECE). Move a stick figure with the direction keys, and knocking one nearby person away with an A/B punch scores 1 point (they do not fall). The people around flock to surround you and punch when close. Being hit reduces the stamina gauge by 1/4, and running out ends it. Not moving and not punching recovers it little by little. The number of people keeps increasing over time. Read the C (the relevant parts of fukuroengine/hero/fukuro.c) in the source zip (fukuro0_1.zip) distributed on the official page and the distributed readme. The details of the coefficients of flocking (separation, alignment, cohesion), drawing, and running and strategy on real P/ECE hardware are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [piece-0-1-d9c2a297-standard.json](piece-0-1-d9c2a297-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
