---
title: "Suzuri — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/free/suzuri.html"]
status: draft
---

# Suzuri — mechanics record

Only the descriptions on the official page and in the distributed readme are connected with types (no source); all 15 items second-read, with gaps in required items. A purely Japanese-style brush-stroke action game (Windows 95). According to the official page, you steer a red brush through obstacles such as stones, approaching shutters and crowds of people towards the goal, with 2 game levels, aiming for new records. The controls and rules are in the help file, which was not read, so the 15 items could not be confirmed. Read only the official introduction page (ISO-2022-JP) and the readme in the distributed ZIP (szr_11.zip). The distributed ZIP is an InstallShield installer containing suzuri.exe, SUZURI.HLP and readme.txt, with no source. The controls and rules are in the help file (SUZURI.HLP), which the readme refers to with "After starting, please see the help", but this session had no means of extracting InstallShield 3's _SETUP.1, so it was not read. Not run either.

As a completion, the help file (SUZURI.HLP) was losslessly decoded from _SETUP.1 (InstallShield 3) in the distributed ZIP and read (the decoding was verified by the bundled readme.txt matching byte for byte the one directly in the distributed ZIP). Move the red brush with the cursor keys, the numeric keypad (2, 4, 6, 8 for down, left, right, up) or the mouse, advancing right without touching the black brush strokes. Moving right makes scrolling faster, and moving left slower. Touching slows scrolling for a while, during which you are invincible. Pass through 9 areas quickly, competing on the time to the goal; the modes are amateur / expert (the brush's top speed). Of the 15 items, 8 were confirmed by the help. Ongoing relations, role changes, resource conversion, residue, score multipliers, difficulty during a run and whether there is failure termination cannot be stated firmly from the document and remain gaps. There is no source, and implementation and running are unconfirmed.

### The author's direct statement

> A side-scrolling obstacle-avoidance action game where you avoid obstacles being drawn with a brush by moving the player, a brush, with the mouse. It features visuals that fade and streak like a real brush.
>
> — The author's direct statement

Next the agent posed 7 questions (how the brush of the obstacles looks and how the strokes remain, the player brush's trail, the relation between obstacles and the player, termination by failure, scoring, difficulty during play, things to collect or use), and the author answered by number:

> 1. The brush is not visible; only the brush writing is shown. It stays forever. It does not fade. It is written little by little within the screen. 2. It leaves a trail but has no effect. 3. The brush does not look at the player. 4. Only the goal. It just gets slower. 5. Time. 6. As areas advance, obstacles become harder to avoid. Each area's gimmick is fixed, and placement is random. 7. None.
>
> — The author's direct statement

"It does not fade" in 1 was read, as the answer to the question "do faded, thinned parts stop hitting, so that hitting changes with time or how it was drawn", as strokes not thinning over time and hitting not changing (interpretation; the "visuals that fade and streak" in the first statement were read as the look of the strokes' texture). The record filled the remaining 7 items with the statements as evidence (author_commentary). Implementation and running have not been confirmed.

## Contents

| Path | Status | Summary |
| --- | --- | --- |
| [windows-1-1-82c713fd-standard.json](windows-1-1-82c713fd-standard.json) | draft | Main 15 items; all 15 items second-read. 8 items confirmed from the help as a completion. Gaps: ongoing_relationships, same_instance_changes, inputs_outputs_consumption, space_and_persistence, score_modifiers, difficulty, termination_and_penalties. The remaining 7 items were filled with the author's statements (quoted in the README), and required items are confirmed: no ongoing relations, role changes, resource conversion or score modifiers; strokes remain forever (movement_trace); it gets harder as areas advance, with random placement; termination only at the goal. Implementation and running are unconfirmed. The remaining 7 items were filled with the author's statements (quoted in the README), and required items are confirmed: no ongoing relations, role changes, resource conversion or score modifiers; strokes remain forever (movement_trace); it gets harder as areas advance, with random placement; termination only at the goal. Implementation and running are unconfirmed. |

[Up to the index](../README.md)

The author's statements above filled the 7 items with gaps, and all 15 items became required items confirmed (evidence a1-* in the record JSON). The descriptions of gaps in the paragraph above are the earlier state.
