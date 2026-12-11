---
title: "Comraid — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java3d/comraid.html"]
status: draft
---

# Comraid — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read, with gaps in required items. A layered-sphere shooter (Java + OpenGL). Advance deeper through layers stacking the timelines of past, present and future; the ship stays in one layer for about 20 seconds and moves to the future. Enemies move between layers, and enemies moving to the past can be defeated again in a future layer, doubling the points each time (paradox). Taking sparks between enemy bullets in the same colour in a row raises points, and red→blue→yellow gives 10000. Grazing also scores. 3 ships; destroying the boss advances the stage. Read the Java (the relevant parts of Comraid/Battery/Craft) in the source zip (comraid1_12.zip) distributed on the official page and the bundled playing manual. The enemy placement of each stage (Stage1–6), each enemy's (crafts) movement and bullets, the details of how rapid/sync points are decided (bnScr), 3D drawing, and running and strategy in a Java + OpenGL environment are unconfirmed. The ship's movement, shooting and laser operation and the movement of enemies between layers come mainly from the manual.

As a completion, StageManager/StageData/EngData/Stage1–6 from the same distributed ZIP were also read, filling the 3 items with gaps, and the required items were confirmed. The boss body and parts are linked by mvBssID (when the body moves the parts move, and when the body is destroyed the parts disappear; parts with mdBssID advance their bullet patterns), and among enemies sharing dattID, when one is destroyed the sync countdown of the rest starts. Enemies hold a reference to the ship and aim at it. An enemy that moved to the past side appears in the next layer as a new enemy from the same spawn data (remaining shield and paradox multiplier) (the role of the same thing does not change). Difficulty is decided by the fixed spawn tables of Stage1–6, with no processing that changes it during a run (the random seed is fixed at 0). When each stage's time (2400–4200 frames) passes after the boss appears, the stage clears even without destroying the boss. The movement and bullet tables of individual enemies are not read.

| Path | Status | Summary |
| --- | --- | --- |
| [java-1-12-59b0bb0e-standard.json](java-1-12-59b0bb0e-standard.json) | draft | Main 15 items; all 15 items second-read. Required items confirmed by completion. |

[Up to the index](../README.md)
