---
title: "Least Best Room — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/flash/lbr/index.htm"]
status: draft
---

# Least Best Room — mechanics record

The main rules of the source distributed on the official page are connected with types; all 15 items second-read / required items confirmed. Apply force to a body joined by cords to climb a room that keeps flowing upward. Falling balls swell and burst when shot, scattering small energy. Energy always decreases, and running out or touching a mine loses the ship. The score is the highest height reached. Firing pushes the body by recoil. Read the ActionScript in the source zip (lbr0_2.zip) distributed on the official page. The internals and collision response of the physics engine (APE), the details of the constraints of Body/Cord/Floor, Title/Store, drawing / sound, identity with the published SWF, running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [flash-0-2-75fa6593-standard.json](flash-0-2-75fa6593-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
