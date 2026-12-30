# ABA Games Star Map

A static web app that lays out the works of ABA Games as a star map. It has no build step and no runtime dependencies.

**[DEMO](https://abagames.github.io/abagames-star-map/)**

Choose a view in the header:

- **Categories**: star clusters by the catalog's categories.
- **Timeline**: years on the horizontal axis, categories on the vertical.
- **Mechanics**: the surveyed variants, placed by how similar their main rules are. The details of a work show its similar works, a comparison and the structure of its rules.

Search in the header doubles as the list of works. With Color in the footer, stars can be colored by Image, Year, Platform, Input, Automation or Isolation. The color stays the same across the views. Copy link in the footer copies a URL that reopens the current view.

Things to know when reading the map:

- The counts are catalog entries, games and tools included, not every work the author has made.
- Star sizes say nothing about popularity or importance.
- Some years are inferred or provisional; these are marked with ≈ when hovering, and the details say which kind of year it is. Works without a known year are placed at the left end of Timeline.
- Images are loaded from the original sites and are not stored here. A work whose image cannot be loaded is shown by its title.
- `play` is the catalog's link category, not a promise that the work runs in today's browsers.

## Keyboard

| Key                    | Action                                                                     |
| ---------------------- | -------------------------------------------------------------------------- |
| `+` / `=`, `-`         | Zoom in, zoom out                                                          |
| Arrows, Shift + arrows | Move the map, move further                                                 |
| `0` / Home             | Full view                                                                  |
| `/` / `F`              | Search and list                                                            |
| `C`, `T`, `M`          | Categories, Timeline, Mechanics                                            |
| `L`                    | Copy a link to the current view                                            |
| `?`                    | Help                                                                       |
| Escape                 | Close, in order: overlapping-point candidates, comparison, search, details |

Map shortcuts do not fire while typing, during IME conversion or inside Help. Browser shortcuts with Ctrl, Command or Alt are left alone.

## Repository layout

Inputs (canonical, edited by hand):

- `sources/abagames_games.csv`: the catalog of works.
- `games/chronology.csv`: the chronology ledger (the years in Timeline).
- `games/mechanics/`: the mechanics survey records (the Mechanics view).

The published site (`docs/`, served by GitHub Pages from the `main` branch's `/docs` folder):

- `docs/index.html`, `style.css`, `app.js`, `mechanics.js`, `layout.js`, `colors.js`: the app.
- `docs/data/`: the generated data the browser reads (`works.json`, `colors.json`, `atlas/`).
- `docs/og.png`: the image of the link card shown when the page is shared. Recapture it with `node scripts/capture-og.cjs` while the HTTP server runs, when the map changes.

Tools:

- `scripts/`: generators and checks. `tests/`: checks and browser tests.

Documents:

- [AGENTS.md](AGENTS.md): working procedures, such as adding a work, and the checks to run.
- [DESIGN.md](DESIGN.md): design decisions and how the views behave.
- [notes/atlas-spec.md](notes/atlas-spec.md): the specification of the Mechanics view.
- [games/mechanics-data-plan.md](games/mechanics-data-plan.md), [games/mechanics/README.md](games/mechanics/README.md), [games/mechanics-stage1.md](games/mechanics-stage1.md): the mechanics survey plan, the rules of the records, and the stage 1 survey.
- [notes/history/](notes/history/README.md): trial reports, audits and the changelog.

## Updating the data

After editing the catalog, run the following with the date the CSV was obtained:

```sh
python3 scripts/update.py --snapshot YYYY-MM-DD
```

It syncs the ledgers, generates `docs/data/works.json`, updates the colors and checks the result. On failure it puts the data and ledgers back. Color generation needs the network, curl, Node, Playwright and Chromium; give the path of an installed Playwright module in `STAR_MAP_PLAYWRIGHT` if needed. Useful options: `--retry-unavailable` retries images that failed, and `--refresh-colors` re-analyses every image.

A new work appears in Categories and Timeline with an unknown year. Settling its year and surveying its mechanics follow "Adding a work" in [AGENTS.md](AGENTS.md).

## Generating the Mechanics data

The files in `docs/data/atlas/` are built from the survey records and the per-item checks; the browser computes no distances or projections. Run the three steps in order after changing the records or the catalog:

```sh
python3 scripts/build-atlas.py        # features, distances, neighbors (standard library)
UV_CACHE_DIR=<a writable place> uv run --no-project --python 3.12 \
  --with umap-learn==0.5.7 --with numpy==2.0.2 --with scipy==1.14.1 --with scikit-learn==1.5.2 \
  --with numba==0.60.0 --with llvmlite==0.43.0 --with pynndescent==0.5.13 \
  --with joblib==1.4.2 --with threadpoolctl==3.5.0 --with tqdm==4.66.5 \
  python scripts/build-atlas-layout.py # projection and measures (pinned versions via uv)
python3 scripts/build-atlas-clusters.py # groups and Isolation (standard library)
python3 tests/atlas-build.py
```

What each file holds and the generation rules are in [the Atlas specification](notes/atlas-spec.md).

## Checks

The full list of checks is in [AGENTS.md](AGENTS.md#checks-always-run-at-the-end-of-a-change-and-check-the-exit-codes). The browser tests (`tests/*.cjs`) use Playwright with Chromium and need the HTTP server running; set `STAR_MAP_PLAYWRIGHT` if Playwright is installed elsewhere. They assume external images cannot be loaded.
