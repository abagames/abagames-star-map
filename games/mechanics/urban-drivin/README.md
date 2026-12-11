---
title: "Urban Drivin' — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu//i/index_pc.html"]
status: draft
---

# Urban Drivin' — mechanics record

The main rules of the source distributed on the official page are connected with types; all 15 items second-read / required items confirmed. The car accelerates automatically; move across the road's width with left and right, and brake with down. On curves, the faster you are, the more you drift outward; leaving the road slows you, and hitting a wall halves your speed. Each gate passed extends the time left; finishing the set laps completes the race, and running out of time is failure. 6 courses and 4 difficulties can be chosen, and the shortest finishing time is recorded. There is no scoring. Read Ud.java in the source zip (urbandrivin_src0_1.zip) distributed on the official page. Course generation (makeCourse and roadside objects), drawing (C3D), the format of saved records, the behaviour of the handset's keys on real hardware, identity with the distributed app (jar), running and strategy are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [iappli-0-1-e09133ed-standard.json](iappli-0-1-e09133ed-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
