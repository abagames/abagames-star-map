---
title: "Hopway — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/vibe-game-coding-testbed"]
status: draft
---

# Hopway — mechanics record

The main rules of the normal browser version at the stored commit f71794977cd6cd4afb203c9528c0084452dd0ca5 are connected with types. Distinguishes 4-way hops / forced slides on oil, car and static contact and delayed death at time-score 0, the score of remaining time × zone multiplier on reaching the top, per-lane car spawning / following / lane changes, and the event start limit and difficulty. All adopted main 15 items second-read against the original sources / required items confirmed. Checked the call counts due to the clock increasing twice, the zone being regenerated twice, the extend conditions, and the absence of the place that sets the drawing cell branch. All event internals / rare same-call cases / engine internals / match with the published version / running / strategy are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [web-7914fb48-standard.json](web-7914fb48-standard.json) | draft | Normal browser main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
