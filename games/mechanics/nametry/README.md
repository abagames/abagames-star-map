---
title: "Nametry — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/ww/nametry.html"]
status: draft
---

# Nametry — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. A game of typing name entry fast (WonderSwan). Walking the cursor person with the X direction keys moves the character board; enter the central character with A and delete with B. Matching the 3 specified characters at the top right adds "ranking points × rank" at that time. Ranking points decrease moment by moment from 100000, and touching an enemy cursor person walking the board reduces them by 5000. It ends at 0. Every 4 entries the character board and the kind of name change, and enemies appear sooner. Read the C (the relevant parts of gamemng/titlemng, and the sizes and kinds of tables in entrytbl.h) in the source zip (nametry1_01.zip) distributed on the official page and the distributed readme. The individual layout of the character board, fisheye drawing, and running and strategy on real WonderSwan hardware are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [wonderwitch-1-01-a32c4fce-standard.json](wonderwitch-1-01-a32c4fce-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
