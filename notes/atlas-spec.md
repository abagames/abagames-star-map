# Atlas specification (the Mechanics view)

The current specification of how the Mechanics view's data is made and shown. The original extension plan (implementation contract draft 0.2-draft) was rewritten into the current content, reflecting the later trials, audits and the author's decisions. The history and the decisions are in [Atlas plan and trials](history/atlas-plan-and-trials.md), [the token audits](history/atlas-token-audits.md) and [the changelog](history/changelog.md); the display decisions are in [DESIGN.md](../DESIGN.md).

The canonical values are the generators (`scripts/build-atlas*.py`) and the output `docs/data/atlas/manifest.json`. When they disagree with this document, the generators are right, and this document is fixed.

Versions at this point:

| Item | Version |
| --- | --- |
| Output format | `atlas-0.1` |
| Generator | `build-atlas.py` 0.9.2 |
| profile | `stage1-core-sets-v1` |
| feature | `stage1-core-sets-v1/tokens-1.2` |
| Projection | `umap-precomputed-0.2` |
| Groups | `clusters-0.6` |
| Record schema, vocabulary | 0.1, 0.6 |

## Purpose and limits of reading

It compares the skeletons of the rules of the surveyed works, so that works with similar rules, structural closeness beyond looks and genre, and works far from any cluster can be found.

- Only the main rules confirmed in stage 1 (the 15 items of [the common check table](../games/mechanics-data-plan.md#stage-1-atlas-common-check-table)) are compared, not all the rules of a work.
- A token is a skeleton of relations with conditions and quantities dropped. Sharing tokens does not mean the conditions and quantities are the same too.
- A position on the map is an approximation for finding neighbours; do not read "far = different", "empty = unexplored" or "cluster = genre". Whether things are similar is judged by the original distance.
- Groups and Isolation are relative values among the surveyed works, and express neither genre, novelty nor merit.
- Exploration by people has not been evaluated yet.

## Generation flow

```text
survey records (games/mechanics/*/*.json) + per-item checks (stage1-checks.json)
→ build-atlas.py           feature tokens, distances, neighbours   manifest, variants, features, distances, neighbors
→ build-atlas-layout.py    UMAP projection, measures              layouts
→ build-atlas-clusters.py  groups, Isolation                      clusters (appended to layouts and manifest)
```

The commands are in [the README's "Generating the Mechanics data"](../README.md#generating-the-mechanics-data). Only the projection runs with versions pinned by `uv`; the others run on the standard library.

- Running an earlier stage removes the stale outputs of the later stages, so that old coordinates or groups are not combined with new distances.
- The canonical survey records are only read, never rewritten.
- If a record's `record_sha256` differs from the value in the per-item checks, generation stops.
- After changing the survey records, check records, vocabulary or catalog (`docs/data/works.json`), re-run all three in order.

## Outputs

The 7 files of `docs/data/atlas/`. The key is `variant_id`; the link to the work is `game_id`, and to the catalog (Categories / Timeline) `catalog_work_ids`.

| File | Contents |
| --- | --- |
| `manifest.json` | Versions, SHA-256 of the input files and outputs, definitions of weights, categories, slots and tokens, counts, excluded variants and reasons, tokens removed by the evidence rules, projection conditions and evaluation, group conditions and evaluation, measure definitions and correlations. Written last |
| `variants.json` | For each variant: the link to the work and catalog, category states, whether it can be compared and placed and why, the Input classification, the year and platform for display, source URLs. `catalog_coverage` is the mapping between catalog items and variants |
| `features.json` | variant → category → token. Each token has the JSON Pointer and claim IDs of its original row, and the kind of evidence |
| `distances.json` | The symmetric distance matrix and its order, reasons for nulls, per-category distances (upper triangle) |
| `neighbors.json` | For each variant: similar works (up to 3 from other works) and other variants of the same work, distances, per-category contributions, shared points and differences |
| `layouts.json` | Mechanics coordinates and projection state, measure values, their basis and reasons for nulls |
| `clusters.json` | Group conditions, groups and members per level, name tokens, stability, representative work, boundary works |

## Targets

One point is one surveyed variant (a version of the rules). At this point 521 variants (511 works) are targets, and all can be compared and placed.

A variant that meets any of the following is excluded from comparison, with the reason code kept in `variants.json` and `manifest.json`.

| Code | Condition |
| --- | --- |
| `not_researched` | `record_kind` is not `researched`, as for a fictional example |
| `reference_check_failed` | The record failed the reference check |
| `check_identity_mismatch` | The record's and the check record's `game_id` / `variant_id` differ |
| `check_not_eligible` | The check record does not have required items confirmed and eligible |
| `target_version_unknown` | The surveyed version is not settled |
| `check_selection_mismatch` | The rows adopted by the check record do not match the record (missing `record_ids` and so on) |
| `record_gap` | The record has a gap, such as an action's effect only in free text |
| `category_incomplete` | One of the 8 categories is unconfirmed |
| `no_confirmed_action` | Not a single confirmed action |

Mapping to the catalog (`catalog_coverage`): of the 527 catalog items, 24 outside the survey's scope (tools, libraries, writings and so on) have no point in Mechanics. 11 works not in the catalog (surveyed as supplementary candidates) have points only in Mechanics.

## Feature tokens

### Categories and weights

| Category | Weight | Main tokens (`TOKEN_DEFINITIONS` is canonical) |
| --- | --- | --- |
| Input | 1 | `signal=`, `temporal=`, `signal>action=`, `key_range=` (when the choice of key is itself the operation) |
| Actions | 1 | `action=<category>`, combinations of continuous and automatic |
| Interactions | 1.5 | `interaction=<actor role>|<operation>|<target role>`, `trigger_op=<trigger>|<operation>`, `relation=<subject role>|<relation>|<object role>` |
| Role transitions | 1.5 | `transition=-{roles removed}+{roles added}` |
| Resource conversion | 1.5 | `state=<category>`, `conversion=<input>|consumed=<bool>><output>` |
| Space/Time | 1 | Dimensions, boundaries, connectivity, scrolling, camera, persistence; how time progresses, dependency on input, time manipulation, `timing=` |
| Scoring | 1 | `score_trigger=`, `score_modifier=` |
| Progression | 1 | `structure=`, `advancement=`, `difficulty=<direction>|<target>`, `termination=<scope>|<outcome>|<category>`, `penalty=` |
| Purpose | 1.5 | Operation purposes `purpose=`, `signal>purpose=`, `item>purpose=` (vocabulary 0.6) |
| Mechanic tags | 0.5 | Per-work tags `tag=` (the author's 2023 tags, or the surveyor's judgement) |

The weights of the first 8 categories are the author's original proposal (not final values); the weights of Purpose and Mechanic tags were set in the omission-audit trial (the author). Changing weights is the author's decision.

### What is not made into tokens

- Quantities, expressions, probabilities, free-text conditions, reversibility, `score_survival_relation`, `derived_patterns`, `hardware_affordances`, rendering. IDs, original names, platforms, years, implementation names. These remain in the details and comparison display.
- Local ID strings. They are expressed by the generic classification and role of what they refer to. Sets of roles are split into single roles (tokens-0.2). None are made from the `target` role of an entity that has other roles too (tokens-0.6).
- Rows supported only by inferred/uncertain claims. A row that includes at least one explicit claim is made into tokens. The exception is Mechanic tags: tags from the surveyor's judgement are tokens too (tokens-1.0).
- Free-text `(unverified)` and `(inferred)` remove a row only when it states that the very thing it acts on cannot be settled. The decisions are written row by row in the generator's `LABEL_DECISIONS`, and generation stops if there is a labelled row with no decision.
- Pausing from a menu (time manipulation with `usage=menu`, tokens-0.3), and processing order within one frame (`timing=sequence`, tokens-0.5).
- Processing that is not a feature of the work (`CONSTRAINT_EXCLUSIONS`): retries forced by jsgame256's character limit (tokens-0.4), invincibility after a miss or on appearing, and the grace period of enemies just after appearing (tokens-0.7). They stay in the records.
- The `trigger_op` of continuous per-update processing with no trigger (tokens-0.8).
- Common tokens held by 40% or more of the variants (tokens-0.9, `COMMON_DROP`, `COMMON_INVERT`). Those whose opposite side is meaningful are replaced by an "absence" token (for example `absent:state=score`); the rest are removed. Those split roughly half and half are kept.
- `signal>purpose=` whose purpose only restates the operation's classification (tokens-1.1).

All removed tokens and the reasons are written out in `manifest.json`.

### Category state

For each category, the cases are distinguished: required slots confirmed with tokens (`known_present`), confirmed and absent (`known_absent`), and unconfirmed (`incomplete`). Unknown is not read as absent. A confirmed category that becomes empty because its usable tokens were removed is `incomplete`.

## Distance

Let A_g and B_g be the token sets of category g.

```text
d_g = 1 - |A_g ∩ B_g| / |A_g ∪ B_g|      (only categories whose union is not empty)
D(A,B) = Σ w_g × d_g / Σ w_g              (summed over active categories)
```

- A category empty on both sides enters neither numerator nor denominator. If only one side is empty, d_g=1.
- Mechanic tags are compared only when both sides have tags. The tag lists are not exhaustive, and the absence of a tag does not mean the absence of the mechanism.
- With no active category, the distance is null (`no_active_category`). The self-distance is 0. Values are 0–1 and symmetric, but the triangle inequality is not guaranteed.

## Similar works

- Up to 3 other works are chosen, smallest original distance first. Each work is represented by its nearest variant; ties go by `game_id`, then `variant_id` in lexical order. Other variants of the same work are listed separately.
- A partner at distance `close_limit` (0.7) or more is not treated as a similar work. If there are none, "No close games" is shown. The top 3 are kept with `close=false` for comparison and checks (the author; the value was re-set after tokens-0.9).
- The reasons for similarity are up to 3 categories with shared tokens, largest weight × shared fraction first. The differences are up to 3 categories with tokens on one side only, largest contribution first. A common absence is not a reason.

## Groups

Groups are made from the original distances, not from the 2D coordinates.

- Average-linkage hierarchical clustering is cut at 3 heights, 0.64, 0.73 and 0.76 (from fine to coarse; re-set to fit the distribution).
- A group without 3 or more different works is not counted. A group of only variants of the same work is not counted either.
- **Stability**: for each case of moving the cut height by ±0.025 and each category's weight by ±20%, the group with the largest member overlap (Jaccard) is found. If it is 0.5 or more in every case, the group is stable. Unstable groups stay in the data but are not shown (the author).
- **Name**: up to 3 tokens held by 60% or more of the group's works, largest difference between the in-group and out-group fractions first. Tokens held by 30% or more of all works are not used. Those that state the same fact in different categories (input and operation, getting items, score triggers, a player removed by a rule and ending in failure) count as one aspect, and only one is chosen per aspect. If no token qualifies, the group has no name.
- **Card values**: tokens held by all, tokens split within the group (30–70%), the representative work (smallest mean distance within the group), boundary works (closer on average to another group).

## Projection

UMAP, `metric=precomputed`, 2 dimensions, `n_neighbors=min(5, N−1)`, `min_dist=0.1`, `random_state=42`. Package versions and the order are fixed in `manifest.json`. It is also projected with seeds 0–3, and the agreement of neighbours and trustworthiness are recorded as the evaluation.

- `n_neighbors=5` because agreement with the near works is higher than with the original 15 (the author).
- With fewer than 5 variants or fewer than 3 different works, there is no projection (`not_enough_comparable_variants`). A point whose coordinates are not finite is `projection_failed` and is not placed.
- Missing distances are not filled with 1 or the mean before projecting. Isolated points are not placed artificially at the centre or edges.
- No alignment to the previous version's layout is done (`alignment` is null).

## Measures

`axes` in `layouts.json` holds, for each variant, the value, its basis and the reason for nulls. Since the Axes view was removed, they are not used as axes but for colour, sorting the list and the "Measures" in the details.

| Measure | Definition | Where used |
| --- | --- | --- |
| Signal variety | The number of kinds of signal referred to by the in-game input mappings | Splits Discrete in the Input colour into "one kind" and "several kinds". Sorting |
| Automation | The fraction of functional actions that are automatic (0–1). Null if any action is not known to be automatic or not | Colour, sorting |
| Role swaps | The number of kinds of change of the same entity where a role is removed and another added | Sorting |
| Year | The first year of the catalog item (including inferred ones, marked as such). Not the year of the surveyed version | Colour (Year), sorting |
| Isolation | The mean distance to the 3 nearest other works. Null if there are fewer than 3 | Colour, sorting |

Do not read the size of a value as complexity or excellence. Rule count (the amount of rules) correlated 0.84 with the number of rows in the record and was measuring the size of the record, so it was removed (the author).

## Display

### Loading and versions

- When Mechanics is first opened (or when the Automation or Isolation colour is chosen in Categories / Timeline), the outputs are read and the version in `manifest.json` and each file's SHA-256 are checked. It uses `crypto.subtle`, so open it in a secure context such as `127.0.0.1`.
- The versions the viewer supports are `SUPPORTED` in `mechanics.js` (format, feature, projection, groups). If the feature or projection version differs, Mechanics is not shown and the reason is given; Categories / Timeline stay usable. If only the groups version differs, only the group display is left out.
- The browser computes no distances, projections or groups.

### Switching views

- Categories / Timeline / Mechanics in the header (C, T, M). Categories / Timeline show catalog items; Mechanics shows variant points.
- Switching moves points according to the mapping between catalog items and variants (one-to-one moves; several variants split and merge; no counterpart fades out or in). The selected work or the point at the screen centre is the reference, and with the reduced-motion setting it switches at once.

### Selection and details

- For a work with several variants, the user chooses the variant; no standard version is guessed. A work outside the survey's scope shows "Not mapped in Mechanics" with the reason, and "Show in Categories" and the like move to the original view. A work outside the catalog shows that it has no image or link, with the source URLs.
- The details show:
  - Similar works: contribution bars and "Shared most in"
  - Compare: shared and one-sided tokens by category
  - Rule structure: the structure of the rules
  - Measures: the 5 measures above
  - Groups: the stable groups it belongs to
- Records based only on the author's statements say so.
- Hovering or focusing a skeleton of rules in the details highlights all variants that have that skeleton and shows the count.
- While selected, variants of the same work are shown with thin lines, and similar works with dotted rings and lines. Line width follows the original distance.
- Direct links: `#view=mechanics&variant=<id>`, `#view=mechanics&group=<id>`. The former `#view=axes` opens in Mechanics.

### Group display

- Only stable groups are lightly filled, as a collection of circles centred on the member points. The level switches by the ratio to the zoom that fits everything (below 1.8×: coarse level; below 3.5×: middle; above: fine).
- The name, the first 2 tokens biased toward the group, is shown above the representative work. A group with no name shows no name on the map, and its card says "A group with no distinctive rules".
- Pressing a name or fill opens the group's card.

### Colour

Color is common to all views, with 6 choices: Image / Year / Platform / Input / Automation / Isolation (Image by default).

- Platform is the catalog's classification in Categories / Timeline, and the environment of the surveyed version in Mechanics.
- Input is the classification of signals: Discrete (one kind / several kinds) / Continuous / Gesture / Mixed / Automatic only / Unknown.
- Year, Automation and Isolation are shown as colour bands. A catalog item takes the value when its corresponding variants agree, "variants differ" when they differ, and "not compared" when it has no counterpart.
- With colours other than Image, points that have turned into images on zooming get a 1px border of the work's colour.

### List

The Search field doubles as the list. In Mechanics, the surveyed variants are followed by the catalog items outside the survey's scope. Sort orders by the 5 measures, largest first (unknown last).

## Change procedure

- **Changing records, checks or the catalog**: run the 3 generators in order. Similar works, groups and coordinates change, so count the changes and write them in [the changelog](history/changelog.md) (how to count is in [AGENTS.md](../AGENTS.md)).
- **Changing the token rules**: raise `FEATURE_VERSION` (`tokens-x.y`), write the author's decision in `TOKEN_DEFINITIONS`, and match `SUPPORTED.feature` in `mechanics.js`.
- **Changing the group conditions**: raise `CLUSTERS_VERSION` and `SUPPORTED.clusters`.
- **Changing the projection conditions**: raise `PROJECTION_VERSION` and `SUPPORTED.projection`.
- **Weights, and token, group and projection conditions**: whether to change them is the author's decision. The agent shows estimates and proposals.

## Not done yet

- Tokens that compare quantities and conditions (`condition-sets`), and putting independent causal relations into the distance.
- Coverage, Diversity, Density, Novelty. Isolation does not look at the order of years, so it is not a substitute for Novelty.
- Alignment to the previous version's layout, and a record of the differences between versions.
- Evaluation of exploration on real devices and by users. Display density in an environment where images can be fetched.
