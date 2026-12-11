---
title: "Mechanic Tags 2023 Snapshot"
type: source
tags: [sources, games, mechanics]
sources: ["https://github.com/abagames/action-mini-game-mechanic-tags", "https://github.com/abagames/action-mini-game-mechanic-tags/tree/f2a12bdf2b75bfdb5f1424af9edf9bc653432170", "https://abagames.github.io/action-mini-game-mechanic-tags/"]
status: draft
updated: 2026-11-06
---

# Mechanic Tags 2023 Snapshot

**Deterministic snapshot**, collected 2026-11-06 from commit `f2a12bdf2b75bfdb5f1424af9edf9bc653432170` (committed 2023-03-04T10:22:48+09:00, the latest of the repository's 34 commits; no later commit exists on the default branch as of 2026-11-06). [mechanic-tags-2023.json](mechanic-tags-2023.json) is regenerated from a local clone at that commit by [collect-mechanic-tags.py](../scripts/collect-mechanic-tags.py); the same commit and catalog CSV give the same file.

The repository is the author's own index of the mechanics in the author's action mini-games. Its README states the classification as the author's: "I have sorted the games that I have created up to this point into tags for each category". The published pages at `abagames.github.io/action-mini-game-mechanic-tags/` are generated from the `src/*.csv` files by `src/generator.js`. This snapshot keeps those data files, not the generated HTML.

## Contents of the JSON

- `files`: the original text of `README.md`, `LICENSE.txt` (MIT) and the six data files `src/categories.csv`, `src/categories_ja.csv`, `src/tags.csv`, `src/tags_ja.csv`, `src/games.csv` and `src/game_urls.csv`, each with its Git blob ID, SHA-256 and byte count. Line endings and encoding are not normalised.
- `tags`: 110 tags, each with its category, the typical game, the English and Japanese overview and description, and the titles of the games that carry it. By category: field 19, rule 16, player 15, weapon 15, on pressed 13, on holding 13, obstacle 8, on tapped location 4, on got item 3, on released 2, on sliding 2.
- `games`: 159 games and 540 game–tag assignments, with each game's play URL from `src/game_urls.csv`.
- Catalog comparison: for each game, the catalog titles whose `link_url` equals its play URL exactly, and the catalog URLs whose title equals its title (whitespace stripped, case folded), against [abagames-games-2026-08-15.csv](abagames-games-2026-08-15.csv). 157 games match by URL. PAKU PAKU and THUNDER match by title only: the catalog links their itch.io pages. No game is unmatched.

## Scope and limits

- This records what the index said at one commit. It is the author's 2023 classification, not a statement about later games or later revisions of the tagged games; games made after the snapshot, such as BOX SNAKE, are absent.
- Absence of a tag on a game is not evidence that the game lacks the mechanic. The index does not state that its tagging is exhaustive.
- `src/game_urls.csv` lists 235 titles, more than the 159 tagged ones; the untagged rows are kept in `files` but not interpreted.
- Interpretation of the tags (what a tag means for a rule record, which tags the Atlas should represent) is outside this page. It is in [the Atlas omission audit](../docs/history/atlas-token-audits.md#atlas-token点検特徴的な要素の見落とし).

## Regeneration

```sh
git clone https://github.com/abagames/action-mini-game-mechanic-tags.git <dir>
python3 scripts/collect-mechanic-tags.py --repo <dir> --commit f2a12bdf2b75bfdb5f1424af9edf9bc653432170 \
  --catalog sources/abagames-games-2026-08-15.csv --output sources/mechanic-tags-2023.json
```
