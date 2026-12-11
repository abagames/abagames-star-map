---
title: "sort-war — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/sort-war"]
status: draft
---

# sort-war — mechanics record

The main TypeScript at the fixed commit is connected to a partial typed record. Checking against the shared dependencies and the second read of all 15 items are not complete.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-29b78fc5-standard.json](web-29b78fc5-standard.json) | draft | A partial record of main input, actions, interactions, scoring, progression and termination. Required items confirmed by completion: classified the shared row as sequence of vocabulary 0.3, the program string as configuration (the vocabulary has no string type, so null), running as mode, and intervals and consecutive errors as time. Split stopping into 3 cases (completion on both sides and continued errors on both), and recorded swaps on both sides in the same round and the handling of non-integer indices. |

Checked code/screen/util and the interpreter's public step / native binding. The second read of all 15 items and confirming real results are not complete.

All 15 items second-read, 10 confirmed, 5 with gaps. Gaps in input / state / space / stop classifications and simultaneous swaps / browser real results are kept.

Rereading the stored original sources filled in the items that had gaps, and all 15 items became required items confirmed (the content is in the table's summary and the r3-* evidence in the record JSON). The descriptions of gaps in the paragraph above are the earlier state.
