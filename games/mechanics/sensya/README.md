---
title: "Sensya — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java/Sensya/Sensya.html"]
status: draft
---

# Sensya — mechanics record

The main rules of the applet classes on the official page (decompiled with CFR) and the official page are connected with types; all 15 items second-read / required items confirmed. A one-button duel. Tanks advancing towards each other from both ends of a bridge each have only 1 shell. Click to fire, and if you let the opponent get too close it fires automatically. Shells drift sideways the farther they fly, and if the drift at the opponent's position is small it hits, scoring in proportion to the square of the distance at that time (farther is higher). On a miss, both approach again. The total of 5 rounds decides the winner against the COM. A Java version of a game included in the microcomputer manga "Hashire! Tiny" for the PC-6001/8001. Read the Java decompiled with CFR 0.152 from the applet classes on the official page (Sensya/SnMain/Tank/Sabot) and the official page. The decompiled result is not the original source, and gotos that CFR could not fully structure remain in SnMain.move. The drawing classes, running and strategy of the applet are unconfirmed.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [java-cb9c459b-standard.json](java-cb9c459b-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
