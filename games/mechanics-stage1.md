---
title: "Game mechanics stage 1 survey record"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://github.com/abagames/crisp-game-lib/tree/4042498623a174c30dc553acfcb11487eb888f51", "https://github.com/abagames/1x111/blob/2afae37919f5d8db9d98f6eb04fa61e966f0eda8/src/gameList.ts", "https://www.asahi-net.or.jp/~cs8k-cyu/palm/oncrdon.html", "https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/index_e.html", "https://www.asahi-net.or.jp/~cs8k-cyu/waba_ruputer/", "https://www.asahi-net.or.jp/~cs8k-cyu/windows/ttn_e.html", "https://www.asahi-net.or.jp/~cs8k-cyu/windows/gr_e.html", "https://www.asahi-net.or.jp/~cs8k-cyu/ww/noiz.html", "https://www.asahi-net.or.jp/~cs8k-cyu/palm/noiz.html", "https://www.asahi-net.or.jp/~cs8k-cyu/java/noiz.html"]
status: draft
---

# Game mechanics stage 1 survey record

Following [the survey plan](mechanics-data-plan.md), a survey ledger was built to go through every game once, the main effects of the existing records were repaired, and the survey moved on to the unsurveyed works. **The stage 1 survey of all targets is complete.** All 508 target candidates (537 candidates minus 29 out of scope) have the 15 required items confirmed, and all 523 real variants recorded have had their second read. This means the required items of the adopted scope are confirmed; it does not include detailed numbers, rare exceptions, coverage of every enemy and stage, the Atlas projection, or the survey of causal relations, hardware affordances and derived patterns (these remain as separate steps). For the 4 works with no surviving material (PingPongDash, SPRINGING TREE, BOUNCY BALLS, ROBOT SWARM) the author's statements are the only basis and the implementation is unconfirmed; the 4 decompiled ActionScript works are settled with their (unverified) labels kept (the author's decision). The per-work survey notes and the history were moved to [archive/mechanics-stage1-log-2026-11-07.md](../archive/mechanics-stage1-log-2026-11-07.md) (with the counts of that time). The results of the pilot on the first 3 works stay in [their own record](../notes/history/mechanics-pilot.md).

## Final state reached

### Recount

Values recounted from the canonical JSON. A candidate is not the same as a work, and is also distinct from the variant counts.

- [Target ledger](mechanics/stage1-targets.json): 539 candidates. required_items_confirmed 510, out_of_scope 29. Incomplete, started and source-unreached: 0. From 537 candidates, catalog additions added 2 ([catalog](catalog.md)).
- [Per-item checks](mechanics/stage1-checks.json): 521 real variants (511 works). All with required items confirmed, second read completed and profile eligible. 2 fewer than 523 variants. The breakdown of the change is in [the work log](../archive/mechanics-stage1-log-2026-11-07.md), but it has not been reconciled here.
- Typed records: 521 real and 1 fictional example. The [source snapshot](../sources/mechanics-stage1-survey.md) has 527 routes and 2,566 sources.

### Record at completion

The values at completion, moved as they were from the "current progress" section of the former handoff document.

The 537 candidates of the [target ledger](mechanics/stage1-targets.json) are in the following states. A candidate is not the same as a work, and is also distinct from the variant counts.

| stage1_status | Candidates | Meaning |
| --- | ---: | --- |
| required_items_confirmed | 508 | The 15 required items of the adopted scope confirmed |
| required_items_incomplete | 0 | Required items still missing |
| started | 0 | Started, but required items not yet confirmed |
| source_unavailable | 0 | Recorded as source not reached |
| out_of_scope | 29 | Recorded as out of scope |

The [per-item checks](mechanics/stage1-checks.json) cover 523 real variants. 523 have the required items confirmed, 0 have gaps, 0 are started. Second read: 523 completed, 0 not_completed. The target ledger and the check table count different units, so neither is altered to make the gap counts agree. (Values after adding ROBOT SWARM.)

The typed JSON is 524 records: 523 real variants and 1 fictional example. The work entries count 504 works (rewinders split into 2 works). The source survey snapshot has 525 routes and 2540 sources. Fetching sources, reading in prose, typed connection, second read, confirming the required items and the Atlas projection are separate steps. **Stage 1 is complete (the author's decision replaced "incomplete").** All 508 target candidates (537 candidates minus 29 out of scope) have the 15 required items confirmed, and all 523 real variants recorded have had their second read. This means the required items of the adopted scope are confirmed; it does not include detailed numbers, rare exceptions, coverage of every enemy and stage, the Atlas projection, or the survey of causal relations, hardware affordances and derived patterns (these remain as separate steps). For the 4 works with no surviving material (PingPongDash, SPRINGING TREE, BOUNCY BALLS, ROBOT SWARM) the author's statements are the only basis and the implementation is unconfirmed; the 4 decompiled ActionScript works are settled with their (unverified) labels kept (the author's decision).

All 294 targets with a stored main.js have a first-read record of the complete update source. The previously reported 441 targets with complete_game_update_source_read is not the count of main.js files. Targets that are fetched and first-read but whose typed record or 15 items are incomplete remain.

## Remaining steps

Detailed numbers, rare exceptions, coverage of every enemy and stage, and the survey of causal relations, hardware affordances and derived patterns have not been started, as separate steps ("Verification and coverage" in the [BACKLOG](../BACKLOG.md)). The Atlas generation and viewer are separate work following [the extension plan](../notes/history/atlas-plan-and-trials.md#aba-games-atlas-viewer-extension-plan). How to update the records, the checks and the canonical files are in [the mechanics records entry](mechanics/README.md).

## History

- [archive/mechanics-stage1-log-2026-11-07.md](../archive/mechanics-stage1-log-2026-11-07.md): the per-work survey notes and history that were on this page, and the history that had piled up in the mechanics records entry.
- [archive/mechanics-stage1-handoff-2026-11-07.md](../archive/mechanics-stage1-handoff-2026-11-07.md): the handoff document to another session.
- [archive/backlog-progress-log-2026-11-05.md](../archive/backlog-progress-log-2026-11-05.md): the history of the same period that was in the BACKLOG.
- [archive/mechanics-vocabulary-pass-2026-11-05.md](../archive/mechanics-vocabulary-pass-2026-11-05.md): the vocabulary pass.
