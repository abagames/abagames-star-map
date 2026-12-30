# Changelog

The sections that were in the [README](../../README.md) were moved here. They are in order, oldest first. The text is as it was except for dates, and counts of works, variants and so on are the values at that time. Later changes are also added as sections at the end. Design decisions are in [DESIGN.md](../../DESIGN.md), and the Atlas trials and audits can be reached from [the index](README.md).

## Catalog additions

The 9 works in the agentic-gamedev-games README were added as the author specified, making 522 works and 17 categories now. ZIG SABER → BLINK SCOPE were added at the head of one_button, and OVERTURN → HEAD RUSH → TWIN VECTOR → UNDERTOW → WRECKFALL → SKYHAUL → DRAFT LINE at the head of browser. All 9 works are from 2026. DRAFT LINE and WRECKFALL are detail links to itch.io. Image colors: extracted for 435, few chromatic colors for 67, no image URL for 20. The former 513 rows are kept in a history CSV.

## Catalog additions and order fix

5 works were added to browser in the canonical CSV as the author specified, making 527 works and 17 categories now (one_button 247, flash 114, browser 104). PILEUP (agentic-gamedev-games; a separate row from the older crisp-game-lib PILEUP) and PARALLAXIA moved to the positions of the author's upstream CSV in the following re-import (below). VOLT KEEPER → COMET SLASH → CHAIN DRIFT (crisp-game-lib-12-games) were placed right after DRAFT LINE. The author confirmed the year of the 5 works as 2026. Image colors: extracted for 440, few chromatic colors for 67, no image URL for 20.

At the same time, a mismatch between the generated works.json and the canonical CSV was fixed. Four minutes after that generation, the CSV had changed to the order PAKU PAKU → ZIG SABER → BLINK SCOPE, but works.json stayed in the old order (the works' contents matched; only the hashes did not). "At the head of one_button" in the "Catalog additions" section above describes the output of that time.

CHAIN DRIFT, COMET SLASH and VOLT KEEPER had their surveyed variants linked to catalog rows and now have years in Mechanics / Axes. Next, on the author's instruction ("a"), stage 1 of PARALLAXIA and PILEUP was surveyed ([PARALLAXIA](../../games/mechanics/parallaxia/README.md), [PILEUP](../../games/mechanics/pileup-getaway/README.md)), and the Atlas was rebuilt. The variants are now 524, and the projection was redrawn as a whole. The groups did not change in number (33, 43, 40) or composition at any of the 3 levels, and the 2 new works are in no group (distance to the nearest work: PARALLAXIA 0.632, PILEUP 0.661). In the group names, one of the 3 tokens changed in h0.60-21 and h0.65-13; which groups are stable did not change. The top 3 "similar works" of the existing 522 variants did not change either. The work count in `tests/` was updated to 527 and the variant count of the Mechanics list to 524, and all checks passed in Chromium (headless, external images blocked). The PNGs were not updated. Moving the Flash files (`flash-browser/shared` → `games`) has no effect, since the star map does not refer to them.

## Re-importing the upstream CSV (Flash links)

The 2026-10-25 update of the author's upstream CSV (games-web-pages) was imported. The links and images of the 114 Flash works became `https://abagames.sakura.ne.jp/flash/<slug>/` (the slug matching `flash-browser/games/`), and the link type of 111 works changed from detail to play. So filtering by play link gives 456. The browser order was also matched to the author's. The 3 12-games works that are not upstream were kept.

Work IDs are made from the title and link, so the IDs of the 114 Flash works changed. Colors were taken again from the new images: 449 extracted, 75 with few chromatic colors, 3 with no image URL (all 524 with a URL were fetched and analyzed). For the Atlas only the work IDs were relinked; features, distances, neighbors, groups and projected coordinates did not change. All checks passed in Chromium (headless, external images blocked).

## Merging the Noiz2sa variants

By the author's decision, Noiz2sa's 4 endless variants that differed only in difficulty were merged into one, making 521 variants. The projection was redrawn as a whole. The number of groups did not change at any of the 3 levels (33, 43, 40). At h0.60 the group with Noiz2sa (A7Xpg, Labyracer, PARSEC47 and others, 9→6) became stable, and its name is now shown. From the h0.65 group (17→13), the 3 Noiz2sa points and BADDALION left, and the 3 words of the name changed. The variant count in `tests/mechanics.cjs` was updated to 521, and all checks passed.

## Excluding the recovery convention, and "No close games"

By the author's decision in [the addendum to the token audit](atlas-token-audits.md#atlas-token-audit-unsuitable-and-self-evident-elements), the rows for the player's invincibility after a miss or on appearing (13 variants, 26 rows) were removed from the Atlas tokens (generator 0.8.0, feature `tokens-0.7`). Titanion's record was split into the invincibility on recovery and the invincibility of CLASSIC's capture beam, and only the recovery side was removed. The 3 similar works changed for 24 of 521. Groups: fine level 33 (26 stable), middle 43 (13), coarse 39 (14).

"Similar games" in the details and the neighbor lines on the map now include only works at a distance below `close_limit`; if there are none, "No close games" is shown. `neighbors.json` still holds 3 as before, each with `close`. The threshold is `CLOSE_LIMIT` in `scripts/build-atlas.py`, 0.6 by the author's decision. 54 of 521 (10%) show "No close games", and 1,309 of the 3-each are shown. `tests/close-neighbors.cjs` checks both cases.

The classifications in the PARALLAXIA and PILEUP records were aligned with the existing records ([PARALLAXIA](../../games/mechanics/parallaxia/README.md)), so PARALLAXIA's nearest became PARSEC47 (0.599). "No close games" is 53.

## Removing the Axes view

By the author's decision, the Axes view was removed. Automation and Isolation moved to Color, Signal variety to the split of Input's Discrete (one kind / several kinds), and all measures, Role swaps included, to sorting (Sort) of the Mechanics list. The outputs were not changed. The analysis and decision are in [DESIGN.md](../../DESIGN.md#removing-the-axes-view). `tests/mechanics.cjs` was updated for the new behavior, and all checks passed in Chromium (headless, external images blocked). The PNGs were not updated.

## Merging the list

By the author's decision, the Map / List switch was removed and the list merged into the Search field. With an empty query it lists all works of the current view (the former limit of 60 was dropped), and in Mechanics Sort orders them. The list follows view switching, and closing the details returns to the selected row. The `L` key and the image grid display are gone. The background is in [DESIGN.md](../../DESIGN.md#merging-the-list-into-the-search-field). The checks were updated for the new behavior, and all checks passed in Chromium (headless, external images blocked). The PNGs were not updated (`mobile-list.png` is still the image of the former list).

## Removing the Group color

By the author's decision, Group was removed from Color. The stable groups at the coarse level are 14 and hold only 143 variants (27%), so as a color most points would be grey. Groups are still shown by the map's shading, names, group cards and "Groups" in the details. The background is in [DESIGN.md](../../DESIGN.md#removing-the-group-color). All checks passed.

## Removing the None color

By the author's decision, None (painting all points the same neutral color) was removed from Color. Search filtering, highlighting of rule skeletons and selection are shown by fading and rings regardless of the points' colors, so the neutral color had almost no role. The background is in [DESIGN.md](../../DESIGN.md#removing-the-none-color). All checks passed.

## Color frames on images

By the author's decision, when a point turns into the work's image on zooming, a 1px square frame of the current color (Year, Platform, Input, Automation, Isolation) is drawn around the image. No frame is drawn for Image (the color comes from the image itself). The background is in [DESIGN.md](../../DESIGN.md#color-frames-on-images). `tests/mechanics.cjs` checks by pixels that the frame follows the color and that there is no frame with Image, and all checks passed. In this environment fetching external images was blocked, so how it looks over actual images was not confirmed.

## Filling in the parties to contacts

In the HOARD SPOUT and TURTLE TIDE records, the contact rows whose actor and target were null were checked against the primary sources and filled in (the relevant paragraph of [the stage 1 survey record](../../games/mechanics-stage1.md)), so the Atlas outputs were rebuilt. PHASERUN left HOARD SPOUT's neighbors (the problem pointed out in [trial 2](atlas-plan-and-trials.md#atlas-trial-2-report-projection-and-axes)). The neighbors changed for 3 works, HOARD SPOUT, PHASERUN and MISSILE GUIDE; for the others only distances changed. The generator and token definitions were not changed.

## Separating periodic scoring

By the author's decision, the trigger `periodic` (scoring by every update or the arrival of a fixed interval) was added to the record vocabulary 0.4, and 46 of the 70 `timeout` score rows moved to `periodic` (the relevant paragraph of [the stage 1 survey record](../../games/mechanics-stage1.md)). The Atlas outputs were rebuilt, and the 3 similar works changed for 26 of 521. `mechanics.js` shows `periodic` as "Scores over time or distance (periodic)" and the remaining `timeout` as "Scores when a timer fires (timeout)". The generator was not changed. The browser test's check of PAKU PAKU's group stopped using a fixed "6 games" and builds the expected value from `clusters.json` (PAKU PAKU's group became unstable this time and is not shown).

## Grace period of enemy appearance

By the author's decision, Labyracer's grace period after enemies appear (the 2 rows split in the record) was removed from the tokens under the same convention as the player's invincibility (`ENEMY_SPAWN_GRACE`; the token set does not change, so the feature version stays `tokens-0.7`). Next, the classification of TYPINGCOMMAND's time rows was fixed, so the Atlas outputs were rebuilt.

## Retargeting difficulty changes

Of the difficulty changes whose target was position, 69 rows were retargeted to the derived state speed, which expresses the amount of movement (the relevant paragraph of [the stage 1 survey record](../../games/mechanics-stage1.md)), so the Atlas was rebuilt. The 3 similar works changed for 64 of 521. The browser test's check of nested groups stopped using the fixed SUB JUMP (its small group became unstable) and picks a work with 2 shown groups from `clusters.json`.

## Sorting out duration

Of the records' `duration`, 27 rows of processing order moved to `sequence` and 4 rows of periods to `frequency` (the relevant paragraph of [the stage 1 survey record](../../games/mechanics-stage1.md)), so the Atlas outputs were rebuilt. The browser test's checks of "a work in no group" and "nested groups" stopped using fixed work names (GRAVITY BOMB, SUB JUMP) and pick them from `clusters.json`.

## distance for remaining distance

Vocabulary 0.5 added `distance` to the state categories (remaining distance, such as to the next appearance; 74 items) (the relevant paragraph of [the stage 1 survey record](../../games/mechanics-stage1.md)), so the Atlas was rebuilt. Together with sorting out duration, the 3 similar works changed for 110 of 521. `mechanics.js` shows remaining distance as "Tracks a distance to the next event", and its difficulty change as "Distances to the next event get shorter over play". A stable group with no token usable for a name (68 works at the coarse level) appeared for the first time, so the map shows no name for it, and the card and list say "A group with no distinctive rules" ([DESIGN.md](../../DESIGN.md)).

## More remaining distances

In the records, 9 remaining distances re-read against the primary sources were moved to `distance` (the relevant paragraph of [the stage 1 survey record](../../games/mechanics-stage1.md)), so the Atlas outputs were rebuilt. The generator and display were not changed.

## Null interactions

Of the interactions whose actor and target were both null, the target was filled in for 25 rows whose effect acts on a single entity (the relevant paragraph of [the stage 1 survey record](../../games/mechanics-stage1.md)), so the Atlas outputs were rebuilt. The generator and display were not changed.

## Continuous processing with no trigger (tokens-0.8)

In the records, the trigger of 251 rows of per-update continuous processing other than scoring was set to null (no trigger) (the relevant paragraph of [the stage 1 survey record](../../games/mechanics-stage1.md)). The generator makes no trigger token (`trigger_op`) from a null trigger (generator, feature `tokens-0.8`; the supported version in `mechanics.js` updated too). Works with "A timer (timeout) causes movement" went from 36% to 17%, and the 3 similar works changed for 71 of 521.

## Sorting out common tokens (tokens-0.9) and re-setting the thresholds

By the author's decision, 32 tokens held by 40% or more of the variants were sorted out (the records were not changed), because common tokens are no basis for similarity.

- **Drop the defaults (8)**: realtime, time advancing independently of input, 2D, bounded, continuous space, no end, fixed camera, no scrolling. The minority values (turn-based, 3D and 1D, unbounded and wrap, grid, stages and so on) remain as separate tokens. When one variant has several values, only the majority value is dropped.
- **Replace with the opposite (3)**: has a score → "Tracks no score", moves → "Has no move action", operation by holding → "No input acts while held". The absence tokens are based on the evidence claims of the whole field (the state list, the action list, the input).
- **Drop (14)**: having a state (position, difficulty, speed, time, mode, multiplier, placement, orientation), rough triggers (contact → state change, contact → destruction, threshold → state change, contact → score, threshold → destruction), difficulty rising over time.
- **Keep (7)**: those split roughly half and half whose opposite is not naturally defined (press, hold, instantaneous input, ending on contact, automatic movement, multiplier), and "continues after a miss", which has several opposites.

Distances between works grew overall (median 0.77→0.91), so by the author's decision the thresholds were re-set from the new distribution. The group cut heights went from 0.50, 0.60, 0.65 to 0.64, 0.73, 0.76 (at each level, the variants in groups are almost the same as before the change: 153, 326, 380), and `close_limit` from 0.6 to 0.7 (no close works: 51; before the change 56). The 3 similar works changed for 477 of 521 (mean overlap 0.58). The correlation (rho) between the amount of rules and isolation rose from 0.02 to 0.19. The browser test's ID of the coarse level stopped using the fixed `h0.65` and is taken from `clusters.json`.

## Operation purposes and the author's tags (tokens-1.0)

By the author's decision in [the omission audit](atlas-token-audits.md#atlas-token-audit-omitted-characteristic-elements), the operation purpose `purpose` and the per-game `mechanic_tags` were added to the record vocabulary 0.6 and given to all 521 records. The vocabulary follows the author's 2023 mechanic tags ([copy](../../sources/mechanic-tags-2023.md)). Generator 0.9.0, feature `tokens-1.0`, added the categories Purpose (weight 1.5) and Mechanic tags (weight 0.5). Mechanic tags are compared only when both works have tags, and tags from the surveyor's judgement (inferred) are tokens too. The viewer supports the 2 categories and the notation of the new tokens ("Hold to extend (purpose)", "Mechanic tag “player: string”" and so on). The 3 similar works changed for 402 of 521 (mean overlap 0.61); no close works: 56 (51 before the change). `close_limit` and the group cut heights were not changed.

Next, by the author's decision, the 16 field tags for space and shape were also put into Mechanic tags (the 3 subject-matter tags were not). 101 of the author's tags were copied to 81 records, and for works with no tags, 199 were given to 163 records by the surveyor's judgement. The weight stayed 0.5 (in estimates, raising it did not bring the stretching works together and only increased the churn of neighbors). Compared with before adding the field tags, the 3 similar works changed for 113 of 521 (mean overlap 0.92); no close works: 62 (56 before).

Next, by the author's decision, purposes that only restate the operation's classification (a move operation's purpose being move, and so on) no longer produce "input → purpose" tokens (generator 0.9.1, feature `tokens-1.1`). They were counting the same thing twice as Input's "input → operation". The `purpose=…` tokens stay. The Purpose weight stays 1.5. Compared with before the change, the 3 similar works changed for 183 of 521 (mean overlap 0.86); no close works: 58. The history is in "Sorting out tokens with overlapping meaning" in [the omission audit](atlas-token-audits.md#atlas-token-audit-omitted-characteristic-elements).

Further, by the author's decision, inputs where the choice of the key pressed is itself the content of the operation (the keyboard layout corresponds to screen positions; typing letters or numbers) were expressed by the record signal's `key_range: whole_keyboard` (6 works). Generator 0.9.2, feature `tokens-1.2`, makes it the Input token `key_range=whole_keyboard`. The 3 similar works changed for 5 of 521.

Next, by the author's decision, the boundary between the record operation categories transform and manipulate was set (changing the shape of the body, or changing another state), and 22 operations were re-sorted. The purpose extend was also given to SIN CAR's operation. The generator and feature versions were not changed. The 3 similar works changed for 40 of 521. SINE CIRCUS and SIN CAR (0.880→0.762), and TAPE J and BOX SNAKE, entered each other's neighbors. The history is in [the omission audit](atlas-token-audits.md#atlas-token-audit-omitted-characteristic-elements).

Next, by the author's decision, 2 tags were added to BallBlast's record and the ring was detached from the player. Only BallBlast's 3 similar works changed, with B BLAST becoming first (0.778→0.752). The history is in [the omission audit](atlas-token-audits.md#atlas-token-audit-omitted-characteristic-elements).

Next, by the author's decision, 3 tags were added to BOXINBOX. Only BOXINBOX's 3 similar works changed (third went from WALLALL to SKI GAME). Its closeness to Noiz (0.509) did not change. The history is in [the omission audit](atlas-token-audits.md#atlas-token-audit-omitted-characteristic-elements).

Next, by the author's decision, a tag was added to FROM FOUR SIDES and the way FROM TWO SIDES's record is written was aligned. The 2 works went from 0.640 to 0.408 and became each other's first. The 3 similar works changed for 10 of 521. The history is in [the omission audit](atlas-token-audits.md#atlas-token-audit-omitted-characteristic-elements).

Next, the 3 cases raised in the closeness audit trial were checked against the primary sources: the way the star mechanism is written in Noiz2's 2 records was aligned with Noiz2sa, and reverse_state was added to WIPE BLADE's purposes (RPS follows the author's tag and was not changed). Noiz2—Noiz2sa went from 0.742 to 0.613, and WIPE BLADE's first became WIPER (0.672). The 3 similar works changed for 7 of 521. The history is in [the omission audit](atlas-token-audits.md#atlas-token-audit-omitted-characteristic-elements).

## Adding works and syncing the ledgers

The ledgers that were fixed by hand every time a work was added to the catalog are now aligned by `scripts/sync-ledgers.py`. `update.py` calls it before building the data.

- **Works added to the catalog**: adds a row with an unconfirmed year (`certainty=unknown`; the author decides the year) to the chronology ledger, and a not-started (`not_started`) candidate and an addition history entry to the target ledger. Updates the placement CSV, the ledgers' "data row" numbers and the `seed_files` hashes.
- **Works removed from the catalog, works whose title or link changed**: only reported as "decide:"; the ledgers are not rewritten.
- **Changed records**: the check values (`record_sha256`, the slots' `record_ids`) are updated only for records marked as read again with `--reviewed`. Others are reported. `check-stage1-research.py` now also detects a mismatch between `record_ids` and the record's items (until now the Atlas silently dropped that variant).

The counts in the browser tests (works, categories, `play`, variants) are read from the data by `tests/expected.cjs`. Works with an unconfirmed year, and works added after the Atlas was built, can now be handled by the tests.

In a working copy, one row was added to the catalog and `update.py` was run. The diffs of the chronology ledger, target ledger and placement CSV were each only the added rows, and the checks and all browser tests passed. Syncing the ledgers is checked by `tests/ledger-sync.py` (additions, reporting removals, reporting and updating changed records).

## Adding SWATH

On the author's instruction ("First, can you add one row for the game SWATH below at the head of the browser games in the csv file", "That approach is fine. Go ahead"), SWATH, a top-down arena shooter from agentic-gamedev-games, was added at the head of browser in the catalog and also put in Mechanics. The catalog snapshot date is 2026-12-11.

- **Year**: the publication year was inferred as 2026 from the year of the commit that added SWATH (4e3d646) (`inferred`). The author had not stated the publication year individually.
- **Record**: `docs/swath/core.js` at the fixed commit 48d3526 and the input wiring in `main.js` were read, and [the record](../../games/mechanics/swath/README.md) (`swath` / `web-1f7ff56b-standard`) was written. The 15 main items were confirmed in a second read against the primary sources. The 42 ships, levels 0–5 and continuing after clear were made one variant as settings of the same rules. By the surveyor's judgement, the author's tag `weapon:auto aiming` was given (inferred).
- **Atlas changes**: 522 variants, 512 works. The number and composition of groups (h0.64: 41, h0.73: 54, h0.76: 54) and the names of stable groups did not change, and SWATH is in no group. The 3 similar works changed for 1 of 521 (SWATH entered third for PARALLAXIA). SWATH's nearest is BLASNAKE (0.723), then PARALLAXIA (0.724); they are farther than the close-works threshold 0.7, so it shows "no close games".
- **Tests**: the checks, 3 Python tests and 10 browser tests passed.

By the author's decision ("2026 is fine. Keeping it the same is fine. auto aiming is fine"), the publication year was confirmed as 2026 and an `author_reported` row was added to the chronology ledger (the inferred row is kept as the history of the evidence). Keeping the ships, levels and continuation as one variant, and the tag `weapon:auto aiming`, were also left as they were.

## Adding EMBER HAWK

On the author's instruction ("Next, add the following in the same way"), EMBER HAWK, a voxel vertical-scrolling shooter from agentic-gamedev-games, was added in the same steps as SWATH. In the catalog it was placed at the head of browser (before SWATH) and also put in Mechanics. The catalog snapshot date is 2026-12-11.

- **Year**: the publication year was inferred as 2026 from the year of the commit that added EMBER HAWK (c4c9e96) (`inferred`). The author had not stated the publication year individually.
- **Record**: `docs/ember-hawk/main.js` (the main rule functions) and `levels.js` (the values of the 7 stages) at the fixed commit 48d3526 were read, and [the record](../../games/mechanics/ember-hawk/README.md) (`ember-hawk` / `web-de9a338c-standard`) was written. The 15 main items were confirmed in a second read against the primary sources. The 3 ships and the normal order and REVERSE were made one variant as settings of the same rules (the surveyor's proposal). The shots are a fixed fan and are not aimed, so the tag `weapon:auto aiming` was not given.
- **Atlas changes**: 523 variants, 513 works. The number and composition of groups (h0.64: 41, h0.73: 54, h0.76: 54) and stability did not change, and EMBER HAWK is in no group. The name of one stable group changed: in the h0.64 group of I'M FRONTLINE, DEADLY BALLS BOUNCE and pongpector, the third word went from `timing=frequency` to `score_modifier=risk`. The 3 similar works changed for 1 of 522 (EMBER HAWK entered first for SWATH). EMBER HAWK's nearest is Comraid (0.624), then Blasnake (0.638) and Noiz2sa (0.656); all 3 are nearer than the close-works threshold 0.7.
- **Tests**: the checks, 3 Python tests and 10 browser tests passed.

By the author's decision ("1. ok 2. ok 3. no tag is fine"), the publication year was confirmed as 2026 and an `author_reported` row was added to the chronology ledger (the inferred row is kept as the history of the evidence). Keeping the 3 ships and the normal order and REVERSE as one variant, and giving no author's tag, were also left as they were.

## Adding DAWN LINE

On the author's instruction ("Add the following in the same way"), DAWN LINE, a night-time anti-gravity racer from agentic-gamedev-games, was added in the same steps as SWATH and EMBER HAWK. In the catalog it was placed at the head of browser (before EMBER HAWK) and also put in Mechanics. The catalog snapshot date is 2026-12-11.

- **Year**: the publication year was inferred as 2026 from the year of the commit that added DAWN LINE (9f42d5c) (`inferred`). The author had not stated the publication year individually.
- **Record**: `docs/dawn-line/sim.js` (the whole of the rules) at the fixed commit 48d3526 and the input wiring in `game.js` were read, and [the record](../../games/mechanics/dawn-line/README.md) (`dawn-line` / `web-7d582986-standard`) was written. The 15 main items were confirmed in a second read against the primary sources. There are no role changes (`known_absent`). The 3 courses were made one variant as settings of the same rules (the surveyor's proposal). No author's tag was given.
- **Atlas changes**: 524 variants, 514 works. The number and composition of groups (h0.64: 41, h0.73: 54, h0.76: 54), stability and the names of stable groups did not change, and DAWN LINE is in no group. No work's 3 similar works changed (0 of 523). DAWN LINE's nearest is DRAFT LINE (0.782), then CAR GATE (0.812) and Urban Drivin' (0.812); they are farther than the close-works threshold 0.7, so it shows "no close games".
- **Tests**: the checks, 3 Python tests and 10 browser tests passed.

By the author's decision ("1. ok 2. ok 3. field:3d"), the publication year was confirmed as 2026 and an `author_reported` row was added to the chronology ledger (the inferred row is kept as the history of the evidence). Keeping the 3 courses as one variant was also left as it was, and the author's tag `field:3D` was given (the author chose it from candidates the surveyor showed). Rebuilding the Atlas with the tag added, the number and composition of groups, stability and the names of stable groups did not change, and the 3 similar works changed for 2 of 524 (DAWN LINE itself, and DAWN LINE entered third for DRAFT LINE). DAWN LINE's nearest is DRAFT LINE (0.767), then GearToyGear (0.777) and Urban Drivin' (0.797); all are farther than the threshold 0.7. The checks and 10 browser tests passed.

## Translating the documents into English

On the author's instruction ("I want to translate all the documents into English"), all Markdown in the repository was translated into English. The history documents keep their numbers, paths and dates as they were, and quotes of the author's words were replaced with English translations (the author's decision). The JSON records, the ledgers and the scripts keep their existing language.

- Scope: the main documents, the history documents and the 515 per-game READMEs under `games/mechanics/`. Proper names stay as they are (業平 / Narihira, the credit 長 健太).
- Translated headings changed their anchors. Links inside the repository were pointed at the new English anchors, and a check of all relative links and anchors in the tracked Markdown found no broken anchors. The links to files that exist only in the KB (such as `BACKLOG.md`, `CONVENTIONS.md` and `archive/`) were already unresolved before the translation and were left as they were.
- Not translated: some script docstrings and comments still name the old Japanese section headings (`scripts/build-atlas.py`, `scripts/build-atlas-layout.py`, `scripts/build-atlas-clusters.py` and `scripts/analyze-atlas.py`), because the scripts were out of scope.
- Tests: the 4 checks, `sync-ledgers.py` ("in step"), `tests/data-update.py`, `tests/ledger-sync.py`, `tests/atlas-build.py` and all 11 browser tests passed.

## Publishing the map with GitHub Pages

On the author's instruction ("I want to publish the map with Pages under docs"), the repository was rearranged so that GitHub Pages can serve `docs/` from the `main` branch.

- `docs/` now holds only the published site: the app (`index.html`, `style.css`, `app.js`, `mechanics.js`, `layout.js`, `colors.js`), the generated data (`docs/data/`) and `.nojekyll`. The canonical inputs, scripts, tests and documents stay outside it and are not published.
- The documents formerly in `docs/` moved to `notes/` (`notes/atlas-spec.md`, `notes/history/`), at the same depth, so relative links from the history keep working. The folder name is the author's decision ("notes is fine").
- The help links in `index.html` (catalog, DESIGN.md, the Mechanics specification) now point to `https://github.com/abagames/abagames-star-map/blob/main/…`, since those files are not on the published site.
- Generators, checks and tests read and write `docs/data/`; `update.py` serves `docs/`. The viewing and test server is now `python3 -m http.server 8765 --bind 127.0.0.1 --directory docs`.
- The Atlas data was regenerated only to record the new input path (`docs/data/works.json`) in the manifest; coordinates, neighbors and groups did not change.
- Tests: the 4 checks, `sync-ledgers.py` ("in step"), `tests/data-update.py`, `tests/ledger-sync.py`, `tests/atlas-build.py`, all 11 browser tests, and a full `update.py` run passed.

## Copying a link to the view

The author asked whether a URL that reopens the current view could be copied to the clipboard and what the UI should be, and told the agent to go ahead with the proposal. "Copy link" was added to the footer with the `L` key, and links now restore Timeline, color, search term, play filter and map position. The design is in [DESIGN.md](../../DESIGN.md#copying-a-link-to-the-view). The data did not change.

- Tests: `tests/copy-link.cjs` was added. The 4 checks, `sync-ledgers.py` ("in step"), the 3 Python tests and all 11 browser tests passed.
