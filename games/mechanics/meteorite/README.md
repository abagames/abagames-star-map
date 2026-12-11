---
title: "METEORITE — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/zaurus/meteo.html"]
status: draft
---

# METEORITE — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. An interception game shooting down meteorites with the keyboard (Zaurus M1-E1). The layout of the keyboard's keys corresponds directly to sight positions on screen (Q is top left), and a laser flies to and destroys the meteorite in the sight of the pressed key. Meteorites approach from above and from the depth of the screen, and one reaching the ground without being locked reduces Left by 1 and shatters all meteorites on screen. Game over after 3. The more meteorites appear, the faster and denser they get. Read the C (the relevant parts of gamemanager/meteo.c/meteo.h) in the source zip (meteorite0_21.zip) distributed on the official page and the distributed readme. The 3D display (GaModel), the individual correspondences between the key code table (keyPos) and screen sections, and running and strategy on real Zaurus M1-E1 hardware are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [zaurus-0-21-124fa52f-standard.json](zaurus-0-21-124fa52f-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
