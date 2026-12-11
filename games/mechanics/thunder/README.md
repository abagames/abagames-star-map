---
title: "THUNDER — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/blob/5f2086b6d8bab3a544d5b4e244c29da451e0389c/docs/thunder/main.js", "https://github.com/abagames/crisp-game-lib/tree/4042498623a174c30dc553acfcb11487eb888f51"]
status: draft
---

# THUNDER — mechanics record

The scope, gaps and evidence are kept in [the stage 1 survey record](../../mechanics-stage1.md) and [the common check record](../stage1-checks.json). This record confirms the main rules of the code; actual play and overall strategy are not surveyed. Rules of other versions or the version included in 1x111 are not mixed in.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [thunder-web-5f2086b-standard.json](thunder-web-5f2086b-standard.json) | draft | Main input, effects, interactions, resources, scoring, progression, termination and evidence at the fixed commit. With vocabulary 0.3 decided by the author, prevLine is classified as the relation linked_to of vocabulary 0.3, and required items are confirmed (migrated to vocabulary 0.3). Repair (the author's instruction, Atlas trial 2): the `turn` that fired both by input and automatically was split into the input `turn` (automatic=false) and `turn-at-edge` (automatic=true), the automatic reversal at the edge. |
