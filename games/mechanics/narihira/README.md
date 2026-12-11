---
title: "業平 / Narihira — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/narihira/index.html"]
status: draft
---

# 業平 / Narihira — mechanics record

The main rules of the source distributed on the official page and the applet description are connected with types; all 15 items second-read / required items confirmed. The ship cannot shoot and moves towards the mouse. Click switches between white and black; bullets of the same colour are absorbed and counted, and hitting a bullet of a different colour is a miss (switching takes 15 frames). It continues after a miss, ends after advancing a set distance, and shows the number absorbed and the number of deaths. There is no scoring. Read the Java in the source zip (narihira_src0_03.zip) distributed on the official page and the applet description page. BulletML interpretation (ActionImpl/BulletmlUtil), the turrets (BatteryImpl) and each stage's definition XML, drawing, identity with the applet (published classes), running and strategy are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [java-0-03-b89d3e94-standard.json](java-0-03-b89d3e94-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
