---
title: "SOROBAN FREAKS — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/palm/srbn.html"]
status: draft
---

# SOROBAN FREAKS — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. An abacus game. At "negaimashite wa", clearing the upper beads gives 1 point. Then an amount like "71 yen nari" appears, and setting the abacus beads to the total so far gives 2 points (3 points for a 3-digit amount). After "en de wa", clear again. It ends after 60 seconds, and score/12 decides the rank. In EXPERT, the bead hints appear 4 seconds (400 ticks) late. Read the C (the relevant parts of gamemanager/soroban/drawsoroban) in the source zip (srbn0_11.zip) distributed on the official page and the distributed readme. The details of where beads are pointed at and the range of movable beads (moveTopDama/moveBtmDama), drawing, and running and strategy on real Palm hardware are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [palm-0-11-c8948272-standard.json](palm-0-11-c8948272-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
