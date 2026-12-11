---
title: "Game mechanics pilot results"
type: game
tags: [game, game-design, workflow]
sources: ["https://github.com/abagames/crisp-game-lib-11-games/tree/5f2086b6d8bab3a544d5b4e244c29da451e0389c", "https://abagames.sakura.ne.jp/windows/tf0_21.zip", "https://github.com/abagames/rrootage/tree/1a4e316f0791b16492597f502426352bcacd1f89"]
status: draft
---

# Game mechanics pilot results

The pilot of [the data plan](../../games/mechanics-data-plan.md) was carried out. **3 works and 6 variants were structured, and the 0.1 schema, initial vocabulary, ID ledger and validator were implemented.** All the JSON can be reached from [the records guide](../../games/mechanics/README.md). This is not the result of surveying all 522 catalog rows, and the Atlas layout and Similarity calculation were not in scope this time.

The existing catalog, individual pages and related principles/libraries/writings were searched across, and the descriptions of existing drafts were not copied as established facts. The target code and official documents were read from the [fixed snapshot](../../sources/mechanics-evidence.md) of the primary sources. New Markdown stays draft; nothing was promoted to done on the author's behalf.

## Targets and scope of checking

| Work | Target | Recorded variants |
| --- | --- | --- |
| PAKU PAKU | crisp-game-lib-11-games, commit `5f2086b6d8bab3a544d5b4e244c29da451e0389c` | Web standard |
| TUMIKI Fighters | Official tf0_21.zip, SHA-256 in snapshot.inputs.tf-code | Windows 0.21 EXTRA |
| rRootage | commit `1a4e316f0791b16492597f502426352bcacd1f89`, README ver.0.24 | NORMAL / PSY / IKA / GW |

Each variant always has the 17 items, filled only as far as known. No actual play was done. The target code was structured on a first read, and a second read checked quantities, instance identity, conditions, processing order and mode differences. Machine checks do not replace this.

Numbers of sections confirmed / partial / not investigated within the survey scope. The numbers are neither a quality score nor a completeness rate. A single partial holds unsurveyed areas of different sizes.

| Variant | confirmed | partial | not_investigated |
| --- | --- | --- | --- |
| PAKU PAKU | 12 | 4 | 1 |
| TUMIKI Fighters | 9 | 8 | 0 |
| rRootage NORMAL | 7 | 9 | 1 |
| rRootage PSY | 7 | 9 | 1 |
| rRootage IKA | 7 | 9 | 1 |
| rRootage GW | 7 | 9 | 1 |

## Summaries by variant

### PAKU PAKU

A press reverses the direction of the automatic movement; the game repeats collecting normal dots and power dots, and ghosts chasing, fleeing and returning as eyes. Only the player wraps at the edges, and during power a contact changes from ending the run to a reward. For comparison, the separation of input and automatic action, the asymmetry of boundaries, and conditional contact effects are usable. The fixed code was confirmed; the library internals, actual play and overall strategy are unsurveyed.

Basis: the evidence and survey_scope of [the PAKU PAKU record](../../games/mechanics/paku-paku/web-5f2086b-standard.json).

### TUMIKI Fighters

Destroying an enemy part produces separate fragments, and collecting them creates separate attached weapons. In EXTRA the slow key both fixes the direction and pulls in, stops the attached objects from being hit, collecting and attacking, and makes the periodic bonus 1/5. For comparison, instance creation, ongoing relationships and multiple effects of the same input are usable. The main code of the official 0.21 was confirmed; all enemy settings, actual play and overall strategy are unsurveyed.

Basis: the evidence and survey_scope of [the TUMIKI Fighters record](../../games/mechanics/tumiki-fighters/windows-0-21-extra.json).

### rRootage NORMAL

Directional movement and holding the laser attack the boss, and in NORMAL the laser also causes slow movement. Holding special, when the stock and reuse gate allow, consumes a bomb and starts bullet cancelling and invincibility. For comparison, compound effects of an input, defence that needs a stock, and the separation of lives and run end are usable. The fixed code was confirmed; generation of all stages, the end paths and actual play are unsurveyed.

Basis: the evidence and survey_scope of [the rRootage NORMAL record](../../games/mechanics/rrootage/windows-1a4e316-normal.json).

### rRootage PSY

Holding special rolls and slows the ship, widening the graze width and increasing the gain. When a bullet leaves the near zone, points and charge are produced; laser hits also add charge, and at the threshold it converts to invincibility. The code also has a branch that, during normal invincibility, goes on to IKA absorption. For comparison, proximity conditions and resource conversion are usable. How often the branch is reached in actual play, all bullet patterns and strategy are unsurveyed.

Basis: the evidence and survey_scope of [the rRootage PSY record](../../games/mechanics/rrootage/windows-1a4e316-psy.json).

### rRootage IKA

A new press of special starts the attribute-change timer, switching the player's attribute partway. Bullets of the same attribute vanish in the near zone and become energy and score; energy is consumed to generate separate shots at the boss automatically. For comparison, the condition of matching attributes and the causal chain of erase, accumulate and counterattack are usable. The fixed code was confirmed; the distribution of all bullet patterns, actual play and overall strategy are unsurveyed.

Basis: the evidence and survey_scope of [the rRootage IKA record](../../games/mechanics/rrootage/windows-1a4e316-ika.json).

### rRootage GW

When the recovery meter is full, continuously holding special builds charge, and at the threshold reflection and invincibility start. Enemy bullets in range are erased to produce separate shots at the boss and score, and after the effect ends the meter recovers. For comparison, a hold gate, a time resource and the conversion into a counterattack by a separate instance are usable. The 40-move condition is inferred from a constant (inferred); real seconds, actual play and overall strategy are unsurveyed.

Basis: the evidence and survey_scope of [the rRootage GW record](../../games/mechanics/rrootage/windows-1a4e316-gw.json).


## Comparisons confirmed in the pilot

| Structure compared | Recorded difference and basis |
| --- | --- |
| Multiple effects from one input | PAKU PAKU's tap reverses direction; movement is a separate automatic action. TUMIKI EXTRA's hold-slow-pull connects to slow/pull-in, and NORMAL's laser to laser-fire/laser-slow. The input mappings and actions can be compared. |
| Conditional reward and danger | PAKU PAKU's eat-ghost during power and normal ghost-hit were made separate interactions. In TUMIKI, pullInCnt>0 stops the attached objects being hit, collecting and attacking. Dropping the condition would leave only the same defence category. |
| Object identity | PAKU PAKU's eyes is a state change of the same enemy. TUMIKI's catch is remove Splinter → create StuckEnemy. GW's reflection is also remove Foe → create Shot. They are not treated under the same word "transformation". |
| The resource that makes defence possible | NORMAL: bomb stock and reuse gate; PSY: graze-meter → invincibility; IKA: matching attribute → energy → shot; GW: recovery complete and continuous hold → reflect. conversions/conditions/causal_relations can keep the difference. |
| Scope of loss | In PAKU PAKU a normal contact ends the run. In TUMIKI/rRootage a life is lost, and the run ends when the spare ships run out. Losing only attached objects continues the life. |

The comparisons in this table are local structures of the fixed code, not proof of fun, optimal strategy, overall survival rate or distances between works. Causal chains with references could be kept, but automatic semantic equivalence of arbitrary condition expressions is not implemented. In mass comparison, a match by tags alone must be kept apart from a match whose conditions were compared against the primary sources.

## Differences and holds kept in the second read

- TUMIKI's NORMAL branch is in the code, but the default is EXTRA, and the boot/title path that was read does not confirm how to select it. It was not registered as a separate public mode and was left in survey_scope.excluded.
- TUMIKI's pull-in does not only protect; it also stops the attached objects attacking. After the key is released, the stop continues until pullInCnt reaches 0. The bonus depends on the state of pullInRatio and was not shortened to a boolean of the pressed state.
- TUMIKI's attached amount → rank enters the ENEMY branch of BulletInst.rank. Since all BulletML is unsurveyed, no quantitative claim is made about how much harder the whole becomes.
- In rRootage PSY during normal invincibility, the position of a break inside a case makes it go on to the IKA same-attribute absorption. The observation in the code was recorded as invincible-fallthrough-absorb. The author's intent and the frequency of execution are not filled in.
- In the enemy bullet handling of IKA/GW, collision with the player's trail comes before the mode's defence. It was kept in execution without assuming that the contact defence always applies first.
- The player's attribute colour differs from visibility, so it was given category=null, classification_status=pending, proposed_value=attribute. It was not added to the vocabulary on the spot.
- The empty no_termination_scopes array of the fictional example in the original plan was connected to claim c4 on the JSON side, and the original plan's text was kept.

The basis for all of the above is the claim.references of each JSON and the [original bytes](../../sources/mechanics-evidence.json). Areas not confirmed remain in gaps/excluded.

## Check results

`python3 scripts/check-game-mechanics.py --self-test` checked 7 records (6 real, 1 fictional). It rejected all 21 kinds of breakage (missing references, wrong reference types, invalid Pointers, missing evidence, missing reasons for inferences, confusing unknown values with empty sets, wrong types/enum values/IDs/dates/versions, mixing in fictional records, mixing in another work's variant, and so on) and invalid enum/set/vector values. The 3 correct enum/set/vector examples were also accepted in memory. An independent Draft 2020-12 check with the existing environment's jsonschema also accepted the 7 records. No extra package dependency was added to the everyday validator.

The snapshot was regenerated from the fetched inputs with the collector, and cmp confirmed byte identity. The KB structure was confirmed with check-kb.sh: 105 Markdown pages, 0 violations. For this layering, the checker's type inheritance, per-layer registration and counting of body pages across all layers were aligned with the conventions. None of these is a record of running code or confirming play.

## Cost and next steps

The inputs this time were 2 distribution archives, 1 official page and 1 existing local Git clone. External fetching was limited to fixed inputs not already in the cache. The primary sources kept are 35 files, 255406 bytes. They can be recounted from the snapshot. The survey effort includes the first setup of the schema/validator, so it is not estimated as the steady cost per work. Time was not measured per person, so the cost for all works is undetermined.

Right after the pilot, the plan was to try the vocabulary and structure on a few more works and fill in details of the existing 6 variants as needed. On the author's instruction of 2026-10-07, the stage 1 survey of all games following [the common check table](../../games/mechanics-data-plan.md#stage-1-atlas-common-check-table) now takes priority. Coverage of every enemy, stage and bullet pattern is not required until all targets have been gone through once, and afterwards only the areas needed for concrete studies are dug into.

When the plan was revised, the main rules had gaps in the records, such as TUMIKI/rRootage's move.effects being empty. The later [start of stage 1](../../games/mechanics-stage1.md) repaired the movement effects and position states of 5 variants and TUMIKI's line-number references. The second read of the other stage 1 required slots is incomplete. The 21 kinds of breakage detected this time are checks of form and references; they do not guarantee semantic coverage of the main effects. The first 6 variants are not treated as already meeting the new profile.

The initial Atlas profile is `stage1-core-sets-v1`, comparing only the 8 categories of the main rules. Leaving score_survival_relation as an overall strategy, reversibility, or the numbers of every enemy unsurveyed does not by itself block placement. Unknown, unclassified or inferred required slots are not turned into known absence. Holds such as the vocabulary item attribute, and checking different structures, are handled within the stage 1 survey of all games.
