---
title: "The Kibasen — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/free/kiba.html"]
status: draft
---

# The Kibasen — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read / required items confirmed. An 8-on-8 cavalry battle (kibasen). Move the mouse forward, back, left and right to run your own cavalry unit and ram enemies. A unit that is rammed staggers and its height shrinks; it also shrinks outside the field, and when it has shrunk completely it leaves. After 45 seconds the side with more remaining wins. Even if you are defeated, if your allies win you go on. Win through the tournament. There is no scoring. Read the C in the source distributed on the official page (stored files from kibsou.lzh) and the distributed readme. The distribution of collision force (the latter half of checkahk), each unit's ability values (teamdat), the details of the AI (mckib), drawing (assembly), sound, and running and strategy on real PC-98 hardware are unconfirmed. The meanings of kibdat's indices ([1] height, [16] original height, [22] speed, [25][26] staggering) are read from assignments and uses (inferred).

### The author's decision

The distributed readme says 3 rounds (first round, semi-final and final), but the code has one more match after the championship display (a 4th match, against the 9th team), and winning it leads to the ending. The author decided to make the 4 matches, as in the code, the rule ("e: 4 matches"). The record's progression and end conditions were already written as 4 matches, following the code.

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

| Path | Status | Summary |
| --- | --- | --- |
| [pc98-6b19053f-standard.json](pc98-6b19053f-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
