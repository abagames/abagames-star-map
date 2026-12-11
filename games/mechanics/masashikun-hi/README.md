---
title: "Masashikun Hi! — mechanics record"
type: game
tags: [game, game-design, workflow]
sources: ["https://www.asahi-net.or.jp/~cs8k-cyu/free/mas_e.html"]
status: draft
---

# Masashikun Hi! — mechanics record

The main rules of the source distributed on the official page and the distributed readme are connected with types; all 15 items second-read, with gaps in required items. An odd athletics meet of doodled stick figures (Windows). Spin the mouse quickly to build power, and left-click at the right moment. Play through 5 events — Kakenukero (run a bumpy track, jump with click), Tobibako (click at the springboard, stop the rising wall and clear it), Ooka (tug of war), human throw (spin and release at 45 degrees) and Fire (dive from a cliff and bounce on a trampoline) — converting each record into at most 20000 points and summing them. Read the Delphi source (the scoring, input and transition parts of mas_main/mas_form and the units of the 5 events) in the source zip (mas1_11e.zip) distributed on the official page and the English readme. The physics within each event (terrain, jumps, springboard, rope, throw and trampoline calculations) comes mainly from the readme; the code confirmed how input is read, the formulas from result to points, and the order of events and number of attempts. Drawing, and running and strategy on real Windows machines are unconfirmed.

As a completion, the processing of the human throw (mas_hng) and Ooka (mas_ook) was read, filling the 2 items with gaps, and the required items were confirmed. In the human throw, while spinning, the opponent is held with the same picture and position as yourself, and releasing the click makes it a thing flying in a parabola with the same position variables (going over the cliff's edge before release is a ring-out where you fall too). In Ooka, you and the opponent hold the man in the middle from both sides, and he moves by the difference of the two pulls.

| Path | Status | Summary |
| --- | --- | --- |
| [windows-1-11e-093490a9-standard.json](windows-1-11e-093490a9-standard.json) | draft | Main 15 items; all 15 items second-read. Required items confirmed by completion. |

[Up to the index](../README.md)
