---
title: "CYWALL — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-games"]
status: draft
---

# CYWALL — mechanics record

The main rules from the hashed version of the stored main.js are partly connected with types. Checked against the cache of the entry at the same commit / linked 1.0.2 engine, and all 15 items second-read. 11 confirmed, 4 with gaps. Gaps in main classifications / important typed effects and limited real-frame results are kept.

Scoring events of periodic scoring were checked in the original sources and their trigger moved to `periodic` of vocabulary 0.4 (the record's vocabulary version was raised to 0.4).

The trigger of ongoing processing done every update other than scoring was changed from running out of time (timeout) to no trigger (null).

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-866e7dfc-standard.json](web-866e7dfc-standard.json) | draft | A partial record of the main rules in 17 sections. Required items confirmed by completion: classified the circle's next reference as linked_to of vocabulary 0.3, the circle you are on as position, and the rotation angle as orientation. Recorded attaching and removing the role of the central danger, and the movement of references continuing after end(). |

All 15 items second-read. circle.next holds the destination object but does not map to the existing relationship vocabulary. Kept as gaps: the role classification of central safety / danger by selection, and the typed connection of main states and post-termination processing.

Rereading the stored original sources filled in the items that had gaps, and all 15 items became required items confirmed (the content is in the table's summary and the r3-* evidence in the record JSON). The descriptions of gaps in the paragraph above are the earlier state.
