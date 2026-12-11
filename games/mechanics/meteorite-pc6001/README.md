---
title: "METEORITE (PC-6001) — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["http://p6ers.net/hashi/bm198909.html", "http://p6ers.net/hashi/archive/meteorite.lzh"]
status: draft
---

# METEORITE (PC-6001) — mechanics record

A BASIC + machine code game for the PC-6001 published in the September 1989 issue of Micom BASIC Magazine (author credited as "長 健太" (Kenta Cho); the copyright notice in the readme is Copyright 1989 Kenta Cho). The layout of 24 keys corresponds to sections dividing the screen into 6 columns × 4 rows, and pressing one writes a blast into that section, erasing falling meteorites. The characters of meteorites that fall on the town (the 24 characters of line 13) remain, and when that share (DAMAGE) reaches 60% it is GAME OVER. Enduring a set time clears the stage, 15 stages in all. There is no score. It has a different work id from [the Zaurus METEORITE](../meteorite/README.md) and is recorded as a separate game_id; no relation between the two is claimed.

The route to the materials was shown by the author. From the introduction page of a third-party PC-6001 archive (Hashi), fetched the distribution archive meteorite.lzh on the same site, and stored the listing (meteorite.txt, added in 2005 by the archive's maintainer), the readme (including the text of the magazine article) and the tape image (meteorite.p6). The 10 DATA lines of the listing (machine code, blast shapes, key table, movement table) and the screen strings matched the tape image. The machine code (about 90 bytes) was disassembled by hand. The VRAM layout is inferred from addresses (inferred), and the ROM processing (EXEC &H1058), the unit of TIME, running and strategy are unconfirmed.

### The author's direct statement

The answer about METEORITE (PC-6001) to the question of whether materials remain:

> 3. http://p6ers.net/hashi/bm198909.html
>
> — The author's direct statement

Confirmation about game_id (the agent asked whether it could use the game_id meteorite-pc6001, separate from the Zaurus METEORITE):

> pc-6001 is a separate id
>
> — The author's direct statement

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [pc6001-1989-5ea3094d-standard.json](pc6001-1989-5ea3094d-standard.json) | draft | Main 15 items; all 15 items second-read, required items confirmed. Recorded from the listing, machine code and magazine article (evidence c-*). |

[Up to the index](../README.md)
