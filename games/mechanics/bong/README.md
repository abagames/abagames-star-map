---
title: "BONG — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/java3d/bong.html"]
status: draft
---

# BONG — mechanics record

The main rules of the source distributed on the official page are connected with types; all 15 items second-read / required items confirmed. Block breaking turned inside out. What you move is not the paddle returning the ball but a gap in the floor; a ball entering the gap falls and the time left drops by 5 seconds. Blocks spit out balls when broken, and those balls can break blocks once they have been returned by the floor. The more balls, the more time continuous hits earn. The game ends when the 7 minutes run out. Read the Java in the source zip (bong_src1_10.zip) distributed on the official page. Racket/BallManager/StageData (the movement and width of the gap, the ball limit, handling of balls at stage clear, block placement) were not reread this time, and the related descriptions come from earlier reading. Input UI, drawing (OpenGL binding), sound, identity with the distributed binary, running and strategy are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [java-1-10-3de6bd2a-standard.json](java-1-10-3de6bd2a-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
