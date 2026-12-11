---
title: "Labyracer — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/vibe-game-coding-testbed"]
status: draft
---

# Labyracer — mechanics record

The main rules of the normal browser version at the stored commit f71794977cd6cd4afb203c9528c0084452dd0ca5 are connected with types. Distinguishes stun from residual smoke / special flags / half-maze regeneration and sweep / fuel / lives / difficulty. All adopted main 15 items second-read against the original sources / required items confirmed. Repaired consumption of residual smoke / value copies of the same id / differences carried over from initialization / the type expression of the maze. All seeds / rare same-update cases / engine internals / match with the published version / running / strategy are unconfirmed.

Rows where enemies stop being dangerous were split into stun and freezing (play mechanisms) and the 120-tick grace after spawning (confirmed in the original sources). By the author's decision, the spawn grace is removed from Atlas comparison.

| Path | Status | Summary |
| --- | --- | --- |
| [web-25a5538b-standard.json](web-25a5538b-standard.json) | draft | Normal browser main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
