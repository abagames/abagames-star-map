---
title: "Noiz2 (Java) — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java/noiz2.html"]
status: draft
---

# Noiz2 (Java) — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. A barrage shooter playable in the browser (Java). Move the ship with the mouse; entering in front of an enemy makes the homing laser lock on and destroy it automatically. Bullets around a destroyed enemy turn into green stars, and keeping taking them raises the points per star (missing halves it). The ship's trail being hit by a bullet loses a ship. 10 scenes of 1000 updates make 1 stage (a middle-sized enemy in the 5th, a boss in the 10th). Stages 1–10 and ENDLESS. Barrages can be added as BulletML files. Read the Java (the relevant parts of Ship/BarrageManager/Bonus/HormingLaser/AttractManager/Noiz2 in the noiz2 package and BulletmlManager/BulletImpl in bulletmlkxml) in the source zip (noiz2_0_21.zip) distributed on the official page and the distributed readme. The individual contents of the BulletML barrage XML (zako/middle/boss) and the interpreter, the randomness of how enemies appear within scenes, drawing, and running and strategy in a Java environment are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [java-0-21-15f2ba9a-standard.json](java-0-21-15f2ba9a-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
