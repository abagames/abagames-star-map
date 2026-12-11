---
title: "Noiz (Java) — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/noiz_java.html"]
status: draft
---

# Noiz (Java) — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. Barrage dodging played with the mouse (Java applet). When a segment of the mouse's trail hits a falling segment bullet, it is a miss and the same level is redone. Dodging for a while moves to the next level, and as levels rise the kinds of barrage change and pile up (the same rules as the Palm version). There is no game over and no saving. Read the Java (the relevant parts of GameManager/Noiz/LevelStatus) in the source zip (noiz_java_src0_5.zip) distributed on the official page and the official page. The barrage shapes and randomness of each curtainmaker class, texture drawing, running and strategy of the applet are unconfirmed. Whether the distributed applet classes match the source is also unconfirmed. The subtraction of lvlTime in resetLevel reads, as in the Palm version, as returning to 80 by the gotoNextLevel right after.

| Path | Status | Summary |
| --- | --- | --- |
| [java-0-5-9213d63c-standard.json](java-0-5-9213d63c-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
