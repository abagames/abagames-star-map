---
title: "RICOCHET PINS — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://raw.githubusercontent.com/abagames/claude-one-button-game-creation/d81f02a0928b35d9c979e9918aa9dc3c2770821b/docs/ricochet_pins/main.ts"]
status: draft
---

# RICOCHET PINS — mechanics record

The main TypeScript at the fixed commit is connected to a partial typed record. Checked the correspondence of difficulty/end/remove in the published bundle of the same revision with the main TS. All 15 items second-read, 13 confirmed, 2 with gaps. Rechecked heat's build-up from shooting, cooling, overheat lock and radius growth. overheated is mode and the radius is body_size, but a shared classification for the heat amount itself is pending, keeping the gaps in main_state_categories and main_interactions. Rare exceptions such as post-termination processing and actual play are left for later.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [web-c788be2a-standard.json](web-c788be2a-standard.json) | draft | A partial record of main input, actions, interactions, scoring, progression and termination. With vocabulary 0.3 decided by the author, heat is the state classification load of vocabulary 0.3, and required items are confirmed. |
