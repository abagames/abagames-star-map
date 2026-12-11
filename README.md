# ABA Games Star Map

A static web app with an English UI that lays out the works of ABA Games as a star map.

It was separated from `work-star-map/` in the author's knowledge base (KB), as of KB `main` be47ee6. Since the separation, this repository is the canonical source of the star map's inputs (the catalog of works `sources/abagames_games.csv`, the chronology ledger `games/chronology.csv`, and the mechanics survey records `games/mechanics/`). The same files on the KB side remain as the record at the time of separation and are not updated. The steps for agents doing work such as adding works are in [AGENTS.md](AGENTS.md).

The history (trial reports, audits, changelog) is gathered in [docs/history/](docs/history/README.md). The path `work-star-map/X` that appears in records from the time inside the KB corresponds to `X` in this repository. Links to pages that exist only in the KB (BACKLOG.md, archive/ and so on) are kept as references at the time of separation.

## Start-up

Run at the repository root. No Node dependencies are needed.

```sh
python3 scripts/build-data.py --snapshot 2026-11-05
python3 -m http.server 8765 --bind 127.0.0.1
```

Open `http://127.0.0.1:8765/` in a browser.

Select a category name to zoom in, drag to move, and zoom with the wheel, a pinch or ＋−. Selecting a work opens its details. Search in the header doubles as the list of works: with an empty query it lists all the works of the current view. Titles and play links can be filtered. From the keyboard, use the category buttons and the Search list. The All button returns to the original map.

Choose the view with Categories / Timeline / Mechanics in the header (C, T, M). The three are equal buttons side by side, and the button of the selected view is shown pressed. Categories is the former Star (star clusters by catalog category). When switching between Categories / Timeline and Mechanics, the points of catalog items move to the positions of the corresponding surveyed variants (splitting if there are several variants, and fading out or in if there is no counterpart). Mechanics is a chart with the 521 variants whose main rules were surveyed in stage 1 as points. The details show similar works (up to 3 by the original distance, and the skeleton of rules they share), a comparison, and the structure of the rules. The colour can be chosen with Color in the footer: Image / Year / Platform / Input / Automation / Isolation. The chosen colour is common to all views (a work keeps the same colour when the view changes). In Mechanics, Sort orders the Search list by each measure (Signal variety, Automation, Role swaps, Year, Isolation), largest first. The Axes view was removed on 2026-11-05 ([DESIGN.md](DESIGN.md#removing-the-axes-view)).

## Structure

Documents:

- [AGENTS.md](AGENTS.md): the agents' work procedures (adding works, checks).
- [DESIGN.md](DESIGN.md): design decisions, references, unverified matters.
- [docs/atlas-spec.md](docs/atlas-spec.md): the specification of the Mechanics view (tokens, distances, neighbors, groups, projection, measures, display, regeneration).
- [docs/history/](docs/history/README.md): the history. The Atlas extension plan and trials 1–3, the token audits, the mechanics pilot, the changelog and the order of events.
- [games/mechanics-data-plan.md](games/mechanics-data-plan.md), [games/mechanics/README.md](games/mechanics/README.md), [games/mechanics-stage1.md](games/mechanics-stage1.md): the mechanics survey plan, the rules of the records, and the state reached by stage 1.

Code and data:

- `index.html`, `style.css`, `app.js`, `mechanics.js`: a browser implementation with no dependencies. `mechanics.js` loads and checks the Mechanics data and handles colours and token notation.
- `scripts/build-data.py`: reads the original CSV and generates JSON with stable IDs and source hashes.
- `scripts/update.py`, `scripts/sync-ledgers.py`: the processing from a catalog update to the star map data, and syncing the ledgers ("Workflow after a CSV update").
- `data/works.json`: 527 rows, the original catalog of 2026-08-15 plus the 9 and 5 specified works. The original strings and URLs are kept.
- `scripts/build-atlas.py`, `scripts/build-atlas-layout.py`, `scripts/build-atlas-clusters.py`, `tests/atlas-build.py`, `data/atlas/`: the Mechanics generators (the projection runs with versions pinned by `uv`), check and outputs.
- `scripts/analyze-atlas.py` (trial 1 counts), `scripts/audit-omissions.py` (the omission audit; run with the author's tag repository fetched locally), `scripts/audit-pair-candidates.py` (candidate pairs for checking closeness): counts for audits.
- `tests/browser.cjs` and others: Playwright checks of operation, data and display. `tests/mechanics.cjs` covers Mechanics (including colours and sorting the list).

## Scope

From afar, star clusters are shown; zoomed in, the works' images. A star's colour is the characteristic colour of the work's image (white: few chromatic colours; grey: not fetched). Star sizes do not express popularity or importance. The initial full view of Star shows all 17 category names, subcategories included. Labels are placed near the top edge of the cluster, and only when they overlap are they moved nearby, with a line showing which cluster they belong to. Subcategory names in Timeline appear when zoomed in.

527 is the number of catalog entries, games and tools included, not the number of lifetime works. The 9 and 5 agentic-gamedev-games works specified by the author have been added. The 5 entries whose destination is `undefined` are kept, without a link button. Works with no image or a failed fetch are shown by title instead.

Images are fetched from the original sites. They may not show, depending on the network and the state of the external sites. Images are not saved locally. `play` is the CSV's link category, not a guarantee that the work can be played in current browsers. KB records are links to Markdown on the local server. A way to read them in a public version would need to be set up separately.

## Checks

In an environment with Playwright, run `node tests/browser.cjs`. If it is installed elsewhere, give the path to the module in `STAR_MAP_PLAYWRIGHT`. Start the HTTP server first.

In Chromium (headless), `tests/mechanics.cjs` was checked in addition to the existing 7 checks. It covers loading the data and checking hashes only the first time, switching views while keeping the selection (the reference point's screen position within 1px), the 3 similar works and comparison and returning with Escape, selecting multiple variants, the explanation for out-of-scope works and not creating a position for them, remembering colours per view, the candidate list for overlapping points, Axes values and order and changing axes, reduced motion, keyboard operation of the list, direct links to a variant, the header at 390px and 320px, and refusal on a hash mismatch. The groups added in the second version (levels by scale, names only for stable groups, group cards, direct links), contribution bars, the count of highlighted shared points, Group colours, the Rule count and Isolation scales and notes, and the notation of `timeout` were also checked. In the same environment, the p95 frame interval for continuous panning was about 17ms, and p95 from selecting a point to showing the details was about 30ms (Star, Mechanics, Axes). In this environment fetching external images was blocked, so the existing PNGs in `tests/` were not updated (`mechanics.png` is in the no-image state). Evaluation on real devices or exploration by people has not been done.

In Chromium, 522 entries and 17 categories, search, selecting works, restoring from individual URLs, filtering down to 340, entries with no destination, the list, the details at 390px width, and no uncaught exceptions were confirmed. The full-view, PC and mobile PNGs are saved in `tests/`. Some external images were confirmed to fetch; the availability of every image was not verified. The feel of operation on real devices and exploration by people have not been evaluated.

## Generating the Mechanics data

The 7 files of `data/atlas/` are built from the canonical survey JSON and the per-item checks. The browser only reads the generated files and computes no distances or projections. What each file holds and the rules of generation are in [the Atlas specification](docs/atlas-spec.md).

```sh
python3 scripts/build-atlas.py        # features, distances, neighbors (standard library); removes a stale layouts.json
UV_CACHE_DIR=<a writable place> uv run --no-project --python 3.12 \
  --with umap-learn==0.5.7 --with numpy==2.0.2 --with scipy==1.14.1 --with scikit-learn==1.5.2 \
  --with numba==0.60.0 --with llvmlite==0.43.0 --with pynndescent==0.5.13 \
  --with joblib==1.4.2 --with threadpoolctl==3.5.0 --with tqdm==4.66.5 \
  python scripts/build-atlas-layout.py # projection and measures; removes a stale clusters.json
python3 scripts/build-atlas-clusters.py # groups and Isolation (standard library)
python3 tests/atlas-build.py
```

No packages are installed into the project's Python; `uv` runs with pinned versions. The browser checks the version in `manifest.json` and each file's SHA-256, and if they do not match it does not show Mechanics and states the reason (Categories / Timeline stay usable). Hash checking needs `crypto.subtle`, so open it in a secure context such as `127.0.0.1`. After updating the survey records, check records or the catalog (`data/works.json`), re-run all three in order.

## Generating the colour data

Uses the HTTP server and Playwright. A network connection is needed.

```sh
node scripts/build-colors.cjs
```

`STAR_MAP_PLAYWRIGHT` can give the location of an installed module. Images are saved temporarily in `/tmp/aba-star-map-image-cache` (changeable with the environment variable `STAR_MAP_IMAGE_CACHE`; in a sandbox that cannot write directly under `/tmp`, point it under `$TMPDIR`), and the colours and source information are written to `data/colors.json`. Saved colour results are reused. To retry images that failed to fetch, add `--retry-unavailable`. The original CSV and the positions of works are not changed. If the catalog hash in the colour JSON does not match, the colours are shown grey rather than reusing wrong ones.

Colour generation results: characteristic colours extracted for 426, 67 images with few chromatic colours, and 20 with no image URL in the original CSV. All 493 with a URL were fetched and analysed. The original image URLs are kept, and only trailing whitespace is removed when fetching. The image contents are as of the fetch, not a restoration of the images as of 2026-08-15.

## Keyboard

`+` / `=`: zoom in, `-`: zoom out, arrows: move the map, Shift + arrows: move further, `0` / Home: full view, `/` / `F`: search and list, `C`: Categories, `T`: Timeline, `M`: Mechanics (pressing the key of the selected view changes nothing), `?`: help, Escape: closes, in order, the candidates of overlapping points, the comparison, the search and the details. Map shortcuts are not triggered while typing in the search field and the like, during IME conversion, or inside the help dialog. Browser operations with Ctrl, Command or Alt are kept. In the list, zooming and moving the map are not triggered.

## Workflow after a CSV update

1. Update the canonical `sources/abagames_games.csv`.
2. Run the following, giving the date the CSV was collected.

```sh
python3 scripts/update.py --snapshot YYYY-MM-DD
```

The update syncs the ledgers → starts a temporary HTTP server → generates data from the CSV → updates the representative colours → checks IDs, URLs and hashes → checks the JavaScript syntax. It does not clash with an existing viewing server and port. Reload the star map afterwards. On failure, the generated JSON and the ledgers are put back as they were before the update. Concurrent updates are refused.

Colour generation needs curl, Node, Playwright and Chromium. In this environment, it can run with the installed Playwright specified:

```sh
STAR_MAP_PLAYWRIGHT=/home/cs8k/github/agentic-gamedev-games/node_modules/playwright \
  python3 scripts/update.py --snapshot YYYY-MM-DD
```

The collection date is not the run date or the publication date, but the day that CSV was obtained. The number of works, the number of categories, the counts in Help and the collection date on screen are updated from the data. New categories are placed automatically outside the existing clusters. Additions and removals may change the layout within a category.

Colours with the same ID and image URL are reused, and colours of removed items are dropped. If only the content of an image was updated without changing its URL, `--refresh-colors` re-fetches and analyses every image. To retry only failed colours, use `--retry-unavailable`. A failed image fetch is recorded as grey and is kept distinct from CSV format errors and browser start-up failures.

Syncing the ledgers (`scripts/sync-ledgers.py`), for works added to the catalog, adds a row with an unconfirmed year to the chronology ledger and a not-started candidate to the mechanics target ledger, and updates the placement CSV and the ledgers' hashes and row numbers. Removing a work or changing a title or link is only reported as "decide:", and the ledgers are not rewritten. Settling the year and the mechanics survey are done separately, following "Adding a work" in [AGENTS.md](AGENTS.md).

This processing updates the star map's derived data. Delivering to a public site is separate work (KB-side pages such as the KB's `games/catalog.md` are no longer updated).

## Timeline with years on the horizontal axis

Switch with "Timeline" in the header or the T key. The horizontal axis is years, the vertical the original catalog's categories. Star colours, selecting works, search, filtering and zooming are shared. Works in the same year and category are laid out in 3 columns within the year's band; the column position means nothing about month, day or order. Sources with a range of years are placed at the start year, and the range is shown in the details.

The placement years of all 527 works are taken from games/chronology.csv. They include 382 publication-year candidates, 17 revised editions and 128 provisional placements; it does not mean the first publication year of every work is settled. The details show the year or range and an English note on the estimate.

After updating the chronology ledger, `python3 scripts/build-data.py --snapshot 2026-11-05` re-imports the years. This snapshot is the current catalog update date. The original 513 rows were collected on 2026-08-15. The normal update.py includes the same import. The placement priority and conflict detection reuse the placement exporter (`scripts/export-game-chronology-placement.py`, moved from the KB), without changing the canonical CSV. A new work whose year is not registered goes in the Unknown band.

`tests/side-view.cjs` checks the years, year order, star spacing, restoring positions on switching, notes, list, mobile and the fit of Help for the 527 entries. It is a test with access to external images blocked. The screenshots are tests/side-overview.png and tests/side-mobile.png.

## Switching between the star map and Timeline

On switching, the star coordinates change in about 720ms. The zoom is kept, and the selected star (or, if none is selected, the star nearest the screen centre that matches the filter) stays at the same screen position. Use All / 0 / Home to see the full view. Panning and zooming can continue during the move, and switching again reverses from the current position. With the OS reduced-motion setting, the animation is skipped.

Keeping every star at the same screen position at once is impossible between different layouts, so the design rearranges the surroundings around the star in focus. Switching does not return to the full view, and keeps the search conditions and selection.

Category names in Timeline are aligned with the average Y of the star centres of all works in the category, fixed at the left edge. Search and filtering do not change the reference position. Only overlapping labels are shifted on screen, with a thin line showing the correspondence with their true height. Switching keeps star positions and zoom, and the labels move smoothly too.

The category bands in Timeline are ordered top to bottom by the average Y of the star centres of all works in each category in Star. This keeps the vertical order across switching, and search and filtering do not change the order. The band heights still follow how crowded the works are.

## Zooming to a work and returning to the place of exploration

Selecting a work zooms and moves in about 520ms and shows the details. The zoom is at least 3×; if it is already higher, the current zoom is kept. Closing the details returns smoothly to the zoom and position when the first work was selected. Selecting another work with the details open does not overwrite the return point.

If Star map / Timeline is switched while the details are shown, the current view is kept, and the original place of exploration is mapped using the star nearest the screen centre before the selection as the reference. When selected from the Search list, it returns to the list, its scroll position and the selected row. On mobile the star is placed toward the top of the screen so the details do not hide it. With reduced motion it switches at once, and manual panning and zooming interrupt the camera move and take over.

`tests/focus-return.cjs` checks zooming and returning, consecutive selections, returning after switching the projection, Escape, reduced motion, list scrolling, and the positions of the star and details on mobile.

Hovering a star shows the work's title, category and year at the left of the footer. Inferred years get ≈, and revised-edition years get revised. When the cursor leaves, it goes back to the count, and hovering is cleared while panning. Hovering or keyboard-focusing a work in the list shows the same. Long text is shortened, and the footer's standard tooltip shows it in full.

Clicking a genre name also zooms and moves smoothly to the cluster in about 520ms. This is common to Star and Timeline; with reduced motion it moves at once.
