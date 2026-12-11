---
title: "Laser Command — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu//i/index_pc.html"]
status: draft
---

# Laser Command — mechanics record

The main rules of the source distributed on the official page are connected with types; all 15 items second-read / required items confirmed. Aim at falling meteorites and destroy them with rapid laser fire (1 point each). While firing, aiming slows. The viewpoint follows the lowest meteorite. A meteorite reaching the surface increases damage, and 3 end the game. Each time one reaches the ground, the other meteorites disappear and difficulty drops a little. Read Mc.java in the source zip (mc_src1_0.zip) distributed on the official page. Dt.java (image data), drawing (C3D), the behaviour of the handset's keys on real hardware, identity with the distributed app (jar), running and strategy are unconfirmed. The aiming position (scx/scy/scz) is assigned inside the drawing processing.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [iappli-1-0-4d5f99e0-standard.json](iappli-1-0-4d5f99e0-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
