---
title: "Barrage Reactor — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/piece/br.html"]
status: draft
---

# Barrage Reactor — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. A shooter bathed in bullet barrages from every direction (P/ECE). Move the ship inside the reactor with the direction keys and turn the turret with A/B. The laser fires continuously and automatically and can destroy the barrage sources moving along the reactor wall and bullets. Destroying them releases fragments, and each one collected is 1 point. Touching a bullet or barrage source loses a ship. Barrages grow stronger over time, the reactor's shape and attacks change every 1000 points, and a ship is added every 3000 points. Read the C (the relevant parts of gamemanager/ship/shot/seed/foe/frag/reactor) in the source zip (br0_1.zip) distributed on the official page, and the distributed readme. The BulletML barrage patterns (bml_*.h) and interpreter (bmlmng/bmlprs), the details of distributing barrage speed and variation from rank, drawing, and running and strategy on real P/ECE hardware are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [piece-0-1-1378e4cb-standard.json](piece-0-1-1378e4cb-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
