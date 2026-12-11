---
title: "Building Racer — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu//i/index_pc.html"]
status: draft
---

# Building Racer — mechanics record

The main rules of the source distributed on the official page are connected with types; all 15 items second-read / required items confirmed. Buildings grow up around the car and keep getting wider after they finish growing. Moving into the next block grows new small buildings in the direction of travel, so keep driving without stopping and slip through the gaps. Braking turns sharply. Time alive is the score, and the higher the score, the faster buildings widen. Crashing ends the game. Read the Java in the source zip (bld_src1_01.zip) distributed on the official page. Drawing (C3D), the behaviour of the handset's key assignments on real hardware, identity with the distributed app (jar), running and strategy are unconfirmed.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [iappli-1-01-902c280a-standard.json](iappli-1-01-902c280a-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
