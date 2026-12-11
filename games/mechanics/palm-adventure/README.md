---
title: "Palm Adventure — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/pavg.html"]
status: draft
---

# Palm Adventure — mechanics record

The main rules of the source distributed on the official page, the bundled sample scenario and the distributed readme are connected with types; all 15 items second-read / required items confirmed. A text adventure player on Palm. Numbered items have a message and up to 4 choices, and pressing a choice's number moves to the destination item. You can return with a bookmark. There are no score, items or randomness, and endings are shown by the text of items with no choices (the bundled sample has GAMEOVER and HAPPY END). Scenarios are converted from CSV and loaded. Read the C (pavg.c/pavg.h) in the source zip (pavg1_02.zip) distributed on the official page, the bundled sample scenario (sample.csv) and the distributed readme. Scenario content is data made by users, and scenarios other than the bundled sample are out of scope. The CSV conversion tool (Java), drawing, and running on real Palm hardware are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [palm-1-02-d300f6af-standard.json](palm-1-02-d300f6af-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
