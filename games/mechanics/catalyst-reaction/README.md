---
title: "Catalyst Reaction — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/solitaire-forge/tree/90ce1174b2ac488324dd569e1910b75923853cbf/src/games/catalyst-reaction"]
status: draft
---

# Catalyst Reaction — mechanics record

The main rules of the source at the stored commit are connected with types; all 15 items second-read. A one-player game with 52 cards. Insert a hand card into the single row on the table; if it and the 2 cards to its left and right, 3 in all, share a number or a suit, all 3 disappear. If not, the card stays on the table. If 3 cards that become adjacent after a removal match, they disappear automatically. Emptying the table wins; running out of hand cards or jamming at 12 cards on the table loses. There is no scoring. The value type of the table's ordered array cannot be expressed in the current vocabulary, leaving 1 item with a gap. Read the per-game directory of solitaire-forge at the stored commit 90ce117. Of the screen side (main.ts) only the parts for input and state updates were read; drawing / effects / tutorial, ai.ts and simulator.ts, the shared types / card view, identity with the published build, running and strategy are unconfirmed.

| Path | Status | Summary |
| --- | --- | --- |
| [web-26a712e0-standard.json](web-26a712e0-standard.json) | draft | Main 15 items second-read, with slots having gaps. With vocabulary 0.3 decided by the author, the row of cards on the table is represented by value_type sequence of vocabulary 0.3, and required items are confirmed. |

[Up to the index](../README.md)
