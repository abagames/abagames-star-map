---
title: "Saeki — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/saeki.html"]
status: draft
---

# Saeki — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. A game of marking answer sheets. Compare the brackets in the expression on the answer sheet on the right with the correct answer on the left, and write a circle with the stylus if it is right, or a check mark (× in the readme) if it is wrong. Marking correctly raises the level by 1, and marking all of a sheet brings the next sheet. It ends when you mark wrongly or after 60 seconds. The higher the level, the more kinds of operation and digits. Read the C (the relevant parts of gamemanager/drawpaper/saeki.c) in the source zip (saeki0_1.zip) distributed on the official page and the distributed readme. For judging the shape of the trail (classification into 8 directions and how rotations are counted), only the conditions were recorded; the details of thresholds, drawing, and running and strategy on real Palm hardware are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [palm-0-1-48c98657-standard.json](palm-0-1-48c98657-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
