---
title: "Re: W32/Badtrance — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/piece/re.html"]
status: draft
---

# Re: W32/Badtrance — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. Trance shooting (P/ECE). Move the ship at the bottom of the screen (left-right) and the sight with the direction keys. While holding A/B, lock onto Re:s and enemy bullets under the sight (up to 8), and releasing sends lasers flying all at once to destroy them. The more locked at once, the higher the points per target. Being hit by an enemy bullet once ends it. Using up the stage's Re:s moves to the next stage in time with a break in the music, for stage number × 500 points. Read the C (the relevant parts of gamemanager/re.c) in the source zip (re1_0.zip) distributed on the official page and the distributed readme. The randomness of the Re:s' movement, drawing of the ground, the details of synchronising sound and screen, and running and strategy on real P/ECE hardware are unconfirmed. player.hp is set to 3 but is never referred to, so it reads as ending after one hit.

| Path | Status | Summary |
| --- | --- | --- |
| [piece-1-0-26213285-standard.json](piece-1-0-26213285-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
