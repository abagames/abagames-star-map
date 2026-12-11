---
title: "Mazer Mayhem — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/xna/mm/index_e.html"]
status: draft
---

# Mazer Mayhem — mechanics record

The main rules of the source distributed on the official page are connected with types; all 15 items second-read / required items confirmed. Move a tank in a maze, turning the shooting direction left and right, shooting balls that fire bullets to swell and burst them. The start of pressing the same button is dash and grenade, and grenades turn nearby bullets into items. Collect the yellow items released on destruction, and pressing left and right turning at once becomes hyper, adding a multiplier to scoring. Destroying the boss ball moves on. Being hit by a bullet loses a spare. Read the C# in the source zip (Mm0_14.zip) distributed on the official page. The adopted scope is the ship / shots / grenades / bonuses / destroying balls / hyper / scoring / stage progression; the kinds and spawn placement of balls and turret barrages (the Stage/Turret/Bullet.Set group), maze generation, physics (PhysicsActor), the details of the Pad's key assignments, drawing / sound, identity with the distributed binary, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [xna-0-14-e564ed5e-standard.json](xna-0-14-e564ed5e-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
