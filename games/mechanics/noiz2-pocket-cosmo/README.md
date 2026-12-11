---
title: "Noiz2 (PocketCosmo) — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java/noiz2_cosmo.html"]
status: draft
---

# Noiz2 (PocketCosmo) — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. A barrage shooter playable in the palm of your hand (PocketCosmo). The same rules as the Java version, played by moving the ship with the stylus. Entering in front of an enemy makes the homing laser lock on and destroy it automatically, and the bullets around it turn into green stars. Keeping taking stars raises the points per star. The ship's trail being hit by a bullet loses a ship. 10 scenes make 1 stage; stages 1–10 and ENDLESS. Read the Java (the relevant parts of Ship/BarrageManager/Bonus/HormingLaser/AttractManager/Noiz2 in the noiz2 package and BulletmlManager/BulletImpl in bulletmlkxml) in the source zip (noiz2_cosmo0_21.zip) distributed on the official page and the distributed readme. The individual contents of the BulletML barrage XML (zako/middle/boss) and the interpreter, the randomness of how enemies appear within scenes, drawing, and running and strategy on real PocketCosmo hardware are unconfirmed. Confirmed by diff that the differences of Ship/BarrageManager/BulletmlManager from the Java version are only display colours and where barrage files are placed.

| Path | Status | Summary |
| --- | --- | --- |
| [pocketcosmo-0-21-9b32dd97-standard.json](pocketcosmo-0-21-9b32dd97-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
