# Instructions for agents

The entry point for agents working in this repository. The canonical sources are: [README.md](README.md) and [DESIGN.md](DESIGN.md) for the star map app and its design decisions, [notes/atlas-spec.md](notes/atlas-spec.md) for the specification of the Mechanics view, [notes/history/](notes/history/README.md) for the history, and [games/mechanics/README.md](games/mechanics/README.md) and [games/mechanics-data-plan.md](games/mechanics-data-plan.md) for the rules of the mechanics records. This page only sums up the order of work and the points that are easy to get wrong.

## What this repository is

- It was separated from `work-star-map/` in the author's private knowledge base (KB). Since the separation, this repository is the canonical source of the star map's inputs.
  - `sources/abagames_games.csv`: the catalog of works (the star map's list of works)
  - `games/chronology.csv`: the chronology ledger (the years in Timeline)
  - `games/mechanics/`: the mechanics survey records (the Mechanics view)
- The same files on the KB side are the record at the time of separation and are not synced from here automatically. Whether to bring changes back to the KB is the author's decision.
- The KB pages (11) that old records cite as evidence are listed in [sources/kb-origin-paths.json](sources/kb-origin-paths.json), and the checks let only these 11 pass without a local file. New records cite files in this repository or URLs as evidence and are not added to this list.
- A path written in code without a link in the Markdown (such as `BACKLOG.md` or `archive/...`) names a KB file or a working file that was not brought into this repository.
- The numbers and paths in the records of `notes/history/` (trial reports, audits, changelog) are not rewritten to match the present state. A `work-star-map/X` there corresponds to today's `X`.

## Rules

- **Keep evidence and interpretation apart.** Distinguish confirmed facts, the author's statements (quoted), and inferences. Do not remove the `(inferred)` and `(unverified)` labels. Do not fill in what is not known; write "unknown" or "unconfirmed".
- **The author decides**:
  - additions to and changes of the vocabulary (`vocabulary.json`)
  - whether to split variants
  - publication years not in the sources
  - putting a work out of scope (out_of_scope)
  - changes to the Atlas weights or generation method
  - whether to bring changes back to the KB

  The agent shows proposals and their basis, and does not decide.
- **The variant rule** (the author's): settings that differ only in difficulty are not variants. Record them as setting states of one variant. Split only when the rules differ, such as end conditions, actions or inputs.
- Edit the canonical JSON (`stage1-*.json`, `registry.json`, records) directly by hand. Do not re-run the output of a temporary work script as canonical. The exception is `scripts/sync-ledgers.py`, which only adds ledger rows to match the catalog and updates the check values (hashes, row numbers, and the `record_ids` of records that were read again). Keep JSON in the format `json.dumps(data, ensure_ascii=False, indent=2) + '\n'`.
- Do not push, publish or tag unless the author asks.
- **Write Markdown in English.** The JSON records and the ledgers keep their existing language.
- **Do not write dates in Markdown** (the author's policy): no work dates, no dates of decisions, no `updated:`. When something changed is in the git history. Publication years of games, dates of sources and the catalog snapshot date (`--snapshot`) may be written. The date fields of the chronology ledger (CSV) and the records (JSON) are filled as before.

## Environment

- For viewing and browser tests, start `python3 -m http.server 8765 --bind 127.0.0.1 --directory docs` at the repository root and open `http://127.0.0.1:8765/`. Hash checks use `crypto.subtle`, so open it at `127.0.0.1`.
- Python runs on the standard library only. The exception is the projection (`scripts/build-atlas-layout.py`), run with pinned versions by `uv run --no-project` (the command is in the README's "Generating the Mechanics data"). In a sandbox, point `UV_CACHE_DIR` to a writable place. Do not pip-install into the project.
- Browser tests and colour generation use Playwright and Chromium. If they are installed elsewhere, pass the module path in `STAR_MAP_PLAYWRIGHT`. The image cache is `STAR_MAP_IMAGE_CACHE` (default `/tmp/aba-star-map-image-cache`).
- An example setup (WSL):
  - Playwright is installed in another project: `STAR_MAP_PLAYWRIGHT=<that project>/node_modules/playwright`. Its Chromium is in `~/.cache/ms-playwright`.
  - In the Claude Code sandbox the network is separate for each command. Start the HTTP server and the tests in the same command. Fetching external images is blocked inside the sandbox.
  - Put `STAR_MAP_IMAGE_CACHE` and `UV_CACHE_DIR` under `$TMPDIR`.
- `tests/mechanics.cjs` assumes an environment where external images cannot be loaded. If external images load, the canvas is tainted and it fails. If the tests rewrite `tests/*.png`, put them back unless the update was intended.
- When chaining commands with pipes, add `set -o pipefail`. This keeps the projection from running on stale data after `build-atlas.py` fails.

## Checks (always run at the end of a change, and check the exit codes)

```sh
python3 scripts/check-game-chronology.py
python3 scripts/check-stage1-survey.py
python3 scripts/check-game-mechanics.py --self-test
python3 scripts/check-stage1-research.py --self-test
python3 scripts/sync-ledgers.py   # checks without writing; act on anything other than "in step"
python3 tests/data-update.py
python3 tests/ledger-sync.py
python3 tests/atlas-build.py
# run the following after starting the HTTP server in the same shell
for t in tests/*.cjs; do node "$t" || echo "FAIL $t"; done
```

## Adding a work

The steps for adding one new game. When adding several, finish 1–3 for each work, then do 4–6 once.

Add a row to the catalog and run `update.py`, and the work appears in Categories and Timeline. `scripts/sync-ledgers.py` does the fixed ledger updates (it is called from `update.py`):

- Adds a row with an unconfirmed year to the chronology ledger.
- Adds a not-started candidate and an addition history entry to the target ledger.
- Updates the placement CSV, the ledger row numbers and the `seed_files` hashes.

Removing a work, or changing a title or link (which changes the work ID), is only reported, not rewritten (the "decide:" lines). Ask the author how to handle it.

### 1. Catalog

1. If the author's upstream CSV (games-web-pages) has a row for the work, match its values.
2. Add a row to `sources/abagames_games.csv`. The columns are `title,image_url,link_url,link_type,platform_name`.
   - `link_type` is `play` or `detail`.
   - Write `undefined` when there is no URL.
   - Follow the upstream order.
3. The work ID is the first 16 hex digits of `sha256(title + "\0" + link_url)`. Changing the title or link changes the ID.

### 2. Star map data and colour

```sh
python3 scripts/update.py --snapshot YYYY-MM-DD   # YYYY-MM-DD is the day the catalog was updated
```

- It aligns the ledgers with `sync-ledgers.py`, then builds `docs/data/works.json` and `docs/data/colors.json`. On failure it rolls back, ledgers included.
- Fetching images needs the network.
- At this point the new work appears in Categories and Timeline (year unconfirmed). In Mechanics it appears as a work not yet surveyed.

### 3. Chronology

1. Keep the automatically added row (`<work_id>:release`, `certainty=unknown`) and add separate rows with an evidenced year. The added PARALLAXIA rows and similar are examples.
   - `record_id` is `<work_id>:<event>`.
   - `catalog_member` is `true`.
   - Put the evidence in `source_url` (such as the commit that added the source).
   - Leave `kb_path` and `kb_status` empty.
   - A year inferred from a commit date gets `certainty=inferred`, with `(inferred)` in `basis`. When the author states the year, add a separate `author_reported` row with the author's words. Keep the inferred row as the history of the evidence.
   - If the sources do not tell the year, do not add a row; ask the author.
2. Rebuild the ledgers and the star map data.

   ```sh
   python3 scripts/sync-ledgers.py --write
   python3 scripts/check-game-chronology.py
   python3 scripts/build-data.py --snapshot YYYY-MM-DD
   ```

### 4. Mechanics survey (to show the work in the Mechanics view)

The survey scope is the 15 items of [the stage 1 Atlas common check table](games/mechanics-data-plan.md#stage-1-atlas-common-check-table). Follow the "Survey procedure" in the same document. Use the recent record [PARALLAXIA](games/mechanics/parallaxia/README.md) as the example: searching each file for `parallaxia` / `catalog-cce48e4d55a563f6` finds items of the same shape.

1. **Target ledger** `games/mechanics/stage1-targets.json`: set the `stage1_status` of the candidate added by `sync-ledgers.py` (`target_id: "catalog-<work_id>"`, `not_started`) to `started`.
2. **Keep the sources**: clone the game's repository locally and keep the files the record is based on at a fixed commit.

   ```sh
   python3 scripts/add-survey-sources.py --target-id catalog-<work_id> --title TITLE --locator <link_url> \
     --repo-url https://github.com/abagames/<repo> --repo-dir <clone> --revision <40-digit commit> \
     --date YYYY-MM-DD <path> [<path> ...] --write
   ```

   - It updates the source snapshot (sources, route, fetch history) and the fetch-stage items of the survey notes.
   - Implementation is `--kind source_code` (the default); README and similar are `--kind documentation`.
3. **Record of the code reading** `games/mechanics/stage1-survey-notes.json`:
   - Add `review_scope: "complete_game_update_source_read"` to that work's note's `subsequent_reviews`.
   - For each of the 15 slots, write `status: "read_unstructured"`, the observation, `source_ids` and locations.
4. **Typed record**:
   - The record is `games/mechanics/<game_id>/<variant_id>.json`.
     - `game_id` is a permanent short name, not made from the title automatically.
     - `variant_id` has the form `<platform>-<first 8 hex digits of the main source's sha256>-<mode>` (for example `web-de55229d-standard`).
   - Put a `README.md` in the same directory (a summary of about 100–200 characters and the list of records).
   - Add the work, variant, `catalog_work_ids` and identity basis to `works` in `registry.json`.
   - Use only the current version of `vocabulary.json`. If a classification is missing, stop and propose it to the author.
5. **Per-item checks** `games/mechanics/stage1-checks.json`:
   - In `variants`, write `record_path`, the adopted Pointers of the 15 slots in 8 categories, `record_ids`, `claim_ids` and the second read.
   - After writing or fixing a record, compare it with the primary sources, then update the check values. `record_sha256`, and the slots' `record_ids` so that they match the record's items, are rewritten.

     ```sh
     python3 scripts/sync-ledgers.py --write --reviewed games/mechanics/<game_id>/<variant_id>.json
     ```

   - Without `--reviewed`, a changed record is only reported as "decide:" and the check values do not change. If `record_ids` disagree with the record, the Atlas drops that variant as `check_selection_mismatch`. `check-stage1-research.py` also detects it.
   - The role_transitions exclusions are given by row number, so add record rows at the end.
6. **Ledger update**: after the second read against the primary sources, set the target's `stage1_status` to `required_items_confirmed` and write `record_paths` and `stop_reason` (what was confirmed and what was left).
7. Pass the 4 checks.

### 5. Regenerating the Atlas

Run the 3 commands of the README's "Generating the Mechanics data" in order, and pass `tests/atlas-build.py`.

The projection is redrawn as a whole, so the positions of existing works move too. Count and report these changes:

- the number and composition of groups
- the names of the stable groups
- the number of works whose top 3 "similar works" changed
- the nearest work to the new work and its distance

### 6. Tests and the record

- The test counts are read from the data (`tests/expected.cjs`), so do not edit them.
- Pass all tests.
- Add a section to the end of [notes/history/changelog.md](notes/history/changelog.md) with:
  - what was added
  - the author's decisions (with the author's words)
  - the counts of change above
  - the test results

## Out of scope

The steps above cover only adding new works to the star map. The following are separate work, done when the author asks:

- widening the survey scope (all enemies and stages, causality, hardware affordances)
- revising the vocabulary or tokens
- adding viewer features
