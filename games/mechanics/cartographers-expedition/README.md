---
title: "Cartographer's Expedition — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/solitaire-forge/tree/90ce1174b2ac488324dd569e1910b75923853cbf/src/games/cartographers-expedition"]
status: draft
---

# Cartographer's Expedition — mechanics record

The main rules of the source at the stored commit are connected with types; all 15 items second-read / required items confirmed. Aces are hidden in the four corners of cards laid face down in a 5×5 grid. Starting from face-up cards, open adjacent face-down cards using hand cards of the same suit or the same number. Starting from 10/J/Q/K needs a hand card of the same number. Each opening and each exchange reduces the deck, and running out of the deck loses. Opening all 4 Aces wins. There is no scoring. Read the per-game directory of solitaire-forge at the stored commit 90ce117. Of the screen side (main.ts) only the parts for input and state updates were read; drawing / effects / tutorial, ai.ts and simulator.ts, the shared types / card view, identity with the published build, running and strategy are unconfirmed. setupGame (dealing and redrawing the central card) was not read, and the description of the layout comes from the README.

| Path | Status | Summary |
| --- | --- | --- |
| [web-b09a8762-standard.json](web-b09a8762-standard.json) | draft | Main 15 items; all 15 items second-read. |

[Up to the index](../README.md)
