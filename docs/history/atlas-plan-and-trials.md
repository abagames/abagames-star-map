# The Atlas extension plan and trials

The 4 documents that were at the root (`atlas-extension-plan.md`, `atlas-trial-1.md`–`atlas-trial-3.md`) were merged into one. The text is unchanged apart from dates, and numbers, paths and phrases such as "next work" and "plan" are as they were at the time. Headings were moved down one level, and headings shared between documents got prefixes such as "Trial 1:". The current specification is in [the Atlas specification](../atlas-spec.md).

| Chapter | Content | Main decisions of the author |
| --- | --- | --- |
| [Extension plan](#aba-games-atlas-viewer-extension-plan) | A design proposal bringing together the 2D Visualization Specification and its review, instructions for the trials, and the draft implementation contract (0.2-draft) | Handling of kinds of evidence and unsettled values |
| [Trial 1](#atlas-trial-1-report-features-distances-neighbors) | Feature tokens, distances, neighbours (523 variants) | Split Interactions into single roles (tokens-0.2), put the outputs in the repository |
| [Trial 2](#atlas-trial-2-report-projection-and-axes) | UMAP projection and initial Axes | n_neighbors=5 (umap-precomputed-0.2), remove menu pause (tokens-0.3) |
| [Trial 3](#atlas-trial-3-report-groups-group-names-rule-volume-isolation) | Groups, group names, rule volume × isolation | The 5 points to confirm as proposed, remove retrying in jsgame256 (tokens-0.4), do not show unstable groups |

## ABA Games Atlas viewer extension plan

A design proposal bringing together the author's 2D Visualization Specification and its review. Following instructions after the initial survey, the stage 1 survey of all games and the required items of the initial comparison profile were aligned. Stage 1 is complete (the 15 required items confirmed for 508 target candidates, the second read of 523 real variants; [the stage 1 survey record](../../games/mechanics-stage1.md#the-final-state-reached)). The state after completion and the author's decisions (handling of kinds of evidence and unsettled values) were reflected in this plan. Trial 1 (features, distances, neighbours) and trial 2 (projection, Axes) were finished, and the first version of the Mechanics / Axes views was implemented. Next, trial 3, testing how to show reasons for similarity and groups and the axis of rule volume × isolation, was planned and carried out, and the viewer's second version was implemented on the author's decisions ([next work](#trial-3-groups-reasons-for-similarity-rule-volume--isolation-plan)). The exploration experience of the author's proposal is kept, and the handling of unsurveyed works, the interpretation of the projection and integration with the existing views are recorded as amendments proposed by the review.

For survey methods and canonical data, see [the plan for expanding the game mechanics data](../../games/mechanics-data-plan.md). This file is a design document of a viewer derived from the KB, not a source that settles the mechanics of individual games.

### Next work (another session starts reading here)

The author instructed that this plan go ahead. The work proceeds in the order trial 1 → trial 2 → viewer implementation → trial 3 → viewer version 2, reporting at the end of each trial and getting the author's decisions before moving on. The sections below (including the contract proposal) are the specification, and this section sets the scope and order of the work.

#### Trial 1: features, distances, neighbours (done)

The generator, checks and outputs were made, and [the trial 1 report](#atlas-trial-1-report-features-distances-neighbors) was written. In the following decisions by the author, Interactions tokens were changed to option (d) (single roles, 2 fragments `actor role|operation|target` and `trigger|operation`, feature version tokens-0.2), 2 ID mix-ups in the check records were rechecked in the original sources and fixed, and ports with a different game_id stay as classified in the registry. 523/523 variants are placement candidates. The remaining points to confirm were also decided by the author (summaries across categories, vocabulary versions and rows with null classification values stay as they are, the outputs go in the repository, the clean-up fragments are decided after trial 2). Below are the instructions for trial 1 (the original scope).

- **Scope**: with the `stage1-core-sets-v1` profile, generate the feature tokens, distances and neighbours of the 523 real variants. The projection (UMAP), Axes and viewer UI changes are not included.
- **Input**: the canonical survey JSON (`games/mechanics/*/*.json`, researched only), the slot judgements and adopted Pointers (`selection`) of [the per-item checks](../../games/mechanics/stage1-checks.json), [the vocabulary](../../games/mechanics/vocabulary.json) and [the registry](../../games/mechanics/registry.json). For variants whose `record_sha256` in the check records does not match the record's actual hash, generation stops and reports. Canonical data is not rewritten.
- **Generator**: `work-star-map/scripts/build-atlas.py`. Trial 1 is written with the standard library only.
- **Output**: manifest.json, variants.json, features.json, distances.json and neighbors.json in `work-star-map/data/atlas/` (format in "Contract for generated data"). layouts.json is made in trial 2. The viewer does not read these yet.
- **Checks**: implement the synthetic data examples of "Fixed examples for verification and acceptance criteria" as checks in `work-star-map/tests/`. Include structural checks of the outputs (symmetry of the matrix, value range, diagonal 0, removing game duplicates from neighbours, the evidence Pointers of tokens).
- **Deliverable**: write the trial report in `work-star-map/atlas-trial-1.md`, with:
  - the number generated, the numbers of placement candidates and exclusions with reasons, and the list of tokens removed by evidence rules (the same as the manifest)
  - the results of checking mixed vocabulary versions and differences in record granularity
  - the results of checking the reasons for similarity and the differences of representative pairs (including close, far, pairs of records with few rows, and records with only the author's statements) against the original sources
  - the overlap of the top 3 neighbours when weights are changed by ±20%
- **Where to stop and ask the author**: before changing weights, the profile or token definitions from the plan, before choosing a measure for vocabulary versions, and when a token cannot be decided for removal by the wording of the rules alone.

#### Trial 2: projection and Axes (done)

The projection and Axes generator and `layouts.json` were made, and [the trial 2 report](#atlas-trial-2-report-projection-and-axes) was written. By the author's decisions, the projection uses n_neighbors=5 (projection `umap-precomputed-0.2`), menu pause was removed from tokens (feature `tokens-0.3`), the actions of 4 works that fired both by input and automatically were split on the record side, and overlaps in Axes use both a list of tied candidates and arrangement at display time. The clean-up fragments go ahead as they are, and reviewing the HOARD SPOUT record became a BACKLOG candidate. 523/523 variants are projected. Below are the instructions for trial 2 (the original scope).

Carried out after the author has checked the results of trial 1. External modules such as UMAP may be installed with `uv` (the author). Do not pip install directly into the project's Python; run with fixed versions using `uv run --with <package>==<version>` and the like, and record the versions used in the manifest. Make layouts.json following "Projection conditions and updating the layout" and "Definition of the initial Axes", and report the agreement rate between neighbours in the original space and 2D neighbours over several seeds.

#### Viewer implementation (first version)

At the author's instruction, Mechanics / Axes were added while keeping Star / Timeline. The scope implemented and the decisions are in [DESIGN.md](../../DESIGN.md#mechanics--axes-views), and the verification results in [the README](../../README.md#verification). Evaluation of exploring on real devices and by users has not been done. Below are the original instructions.

Following "Integration with the existing star map", "UI state and transitions" and after, add Mechanics/Axes without breaking the existing Star/Timeline. Keep the existing policy of a static implementation without dependencies on the browser side ([README](../../README.md)).

#### Trial 3: groups, reasons for similarity, rule volume × isolation (plan)

The generator, checks and outputs were made, and [the trial 3 report](#atlas-trial-3-report-groups-group-names-rule-volume-isolation) was written. Then the author took all 5 points to confirm as proposed (Input and Actions as one aspect in group names, no names for unstable groups, a changed display for score `timeout` with checking the vocabulary going to the BACKLOG, offering Rule count and Isolation as choices, silhouette for the boundary). In further decisions, commonplace elements were removed from group names, unstable groups are not shown, and the retrying in jsgame256 was removed from comparison (feature `tokens-0.4`). In the decisions of the following [token audit](atlas-token-audits.md#atlas-token-audit-unsuitable-and-self-evident-elements), the processing order `timing=sequence` was removed (feature `tokens-0.5`). Reflecting this, the viewer's second version was implemented ([DESIGN.md](../../DESIGN.md#mechanics--axes-version-2-groups-and-reasons-for-similarity)). Below are the instructions for trial 3.

The author asked for a way of showing, in the overall map, "why the works near a work were judged similar" and "for what reason a cluster is clustered", and instructed that trial 3 be planned in the following form.

- The map of similarity (Mechanics) carries areas of groups made from the original distances, names from their characteristic tokens, and neighbour lines.
- Add "rule volume × isolation" to Axes. Groups are shown by colour, and the operation of lighting up the map from shared points is used in both views.
- In the prototype, measure the correlation of the two axes, and adopt them as axes only after it is low enough.

Background: the reproduction of neighbours in the 2D layout is low (trial 2, agreement of 10 neighbours 0.374). So explanations of closeness and clusters are made not from on-screen positions but from the original distances and tokens. Also, the original idea of rarity (the average rarity of held tokens) had a correlation of 0.64 with rule volume in tallies. Many of the 793/1874 tokens held by only 1 work are combination tokens (conversion 260, interaction 245, relation 153, transition 67), reflecting how finely records combine things. So rarity is replaced by isolation in the original distance.

How to proceed is the same as trials 1 and 2: offline generation and a report first, then viewer version 2 after the author's decisions.

**Generation (offline)**

- **Groups**: apply hierarchical clustering (average linkage as the initial value) to the original distances in `distances.json`, making groups per variant. Not from 2D coordinates.
  - Output several cut heights. Coarse and fine levels are candidates for showing names by scale in viewer version 2.
  - Groups below the minimum size (initial value: 3 or more different games) count as "not in a group".
  - Groups made only of several variants of the same game do not count as groups.
  - Record the size of groups both in variants and games. Variants with null distances do not enter groups, with the reason recorded.
- **Certainty of groups**: record how much of the same group remains when weights change by ±20% and when the cut height moves up and down (for example the overlap rate of members). Groups that do not remain are unstable, and whether to name them is the author's decision.
- **Group names (characteristic tokens)**: from the rate of occurrence inside and outside the group, choose up to 3 tokens leaning towards the group.
  - Keep the rate inside the group, the overall rate and the count as they are.
  - Confirm that tokens held by most of the whole (for example 2D 503/523, endless 424/523) drop out naturally in the leaning computation.
  - Names are shown in the existing `tokenText` style. These are tokens with conditions and quantities dropped, so they mean "the skeleton is shared", not genre names or the author's classification. The display says they are generated summaries.
- **Values for group cards**:
  - Tokens common to all members
  - Tokens split within the group (those with an intermediate rate inside the group)
  - Representative work: the variant with the smallest average distance to the other members
  - Boundary works: variants whose minimum distance to another group is smaller than the average distance within their own group
- **Rule volume**: the number of distinct tokens confirmed within the comparison profile. It also depends on how fine-grained the record is, so it is not interpreted as the game's complexity or merit.
- **Isolation**: in the original distance, the average distance to the 3 closest works excluding the same game (with the same choice of representative variant as Nearest).
  - If fewer than 3 works can be compared, null with the reason recorded.
  - It does not consider time, so it is not the Novelty of "Future analysis measures". It is a relative value among the 523 surveyed variants, and does not mean novelty in the world.
- **Checking correlation**:
  - Give the rank correlation of rule volume and isolation. The guideline for adoption is |ρ|<0.3, and the guideline itself is also confirmed with the author in the report.
  - Compare and report alternatives if it exceeds the guideline: (a) remove rule volume from the axes and make it the size of points, (b) make isolation the residual after removing the effect of rule volume by regression.
  - Also check the correlation of isolation with the following: the number of record rows, the number of active categories, and whether the record has only the author's statements. This is to see whether thin records look like isolation.
- **Consistency with 2D**: measure how much group members cluster on the UMAP (for example the share of the same group among the 5 nearest points in 2D). This is material for deciding, in viewer version 2, whether to draw groups as areas or only as colour and outline.

**Output**

- Create `data/atlas/clusters.json` and record the groups version `clusters-0.1` in the manifest. Include the list of groups, members at each level, characteristic tokens, certainty, representative works and boundary works.
- Add `rule_count` and `isolation` to the Axes in `layouts.json`. The format of values, basis and null reasons is the same as existing axes.
  - Until adoption is decided by the correlation check, they may be in `axes_available` but are not offered as choices.
  - Updating the viewer's supported version (`SUPPORTED`) is done in viewer version 2.
- Feature versions, distances and the projection are not changed.

**Checks**: confirm with synthetic data that:
- works with the same tokens enter the same group.
- tokens held by all are not chosen for names.
- groups of only variants of the same game are not counted.
- the isolation of works with exactly the same features is 0.
- works without enough comparison partners are null.

Structural checks of the outputs (group members do not duplicate, hashes match) are also added to `tests/atlas-build.py`.

**Report**: write the following in `work-star-map/atlas-trial-3.md`.
- The number of groups and distribution of sizes, the number of works not in a group
- Each group's name (characteristic tokens and rates) and certainty
- For a few of the main groups, the results of checking the members' records against the original sources: whether the name correctly states the members' rules, and where it misses.
- The works at the top and bottom of isolation, and their relation to thin records
- The correlation of rule volume and isolation, and the comparison of alternatives
- Consistency with 2D

**Where to stop and ask the author**:
- When changing the linkage method, cut height or minimum size from the initial values
- Whether to name unstable groups
- How group names are written
- How to handle the correlation exceeding the guideline
- Whether to offer the new axes as choices

**Viewer version 2 (after the decisions of trial 3)**:

- Details panel
  - For each similar work, show the per-category contribution as a bar of 8 segments.
  - Hovering or focusing a shared point lights up the works that have it on the map. Used in both Mechanics and Axes, without hiding that common points light up everything.
- Mechanics
  - Draw neighbour lines from the selected work to its 3 similar works. Line thickness is set by the original distance, and lines are drawn even to partners far away in 2D.
  - Show group areas and names at the coarse and fine levels depending on scale.
  - Provide group cards (shared points, split points, representative work, boundary works).
  - Show groups of low certainty faintly, or not at all.
- Axes
  - Add rule volume × isolation in the form decided for adoption.
  - Show groups by colour only, without overlaying areas or names, because on axis charts closeness does not mean similarity.
- For the selected work, colouring by closeness when one category is chosen (per-category closeness) is a candidate after the features above.

All of these are made from the existing `neighbors.json` and `features.json` and the new `clusters.json`, with no new analysis in the browser.

### Purpose and exploration experience

Explore works with similar rules, structural similarities beyond appearance and genre, biases by era and platform, and works that are characteristic within the comparison set.

The centre of the experience is "see the whole → choose → understand the structure → see similar works → compare the differences between two". A large amount of information is not the goal of the permanent display; it is compressed into position, similar works, and causal structures with evidence.

### Proposal for integration with the existing star map

The proposal keeps the current Star and Timeline and gathers them into the following controls.

```text
View:  Star / Timeline / Mechanics / Axes
Color: Image / Year / Platform / Input / None
Search
```

The author's original proposal had 2 views, Similarity / Axes, with Similarity as the initial display and Year as the initial colour. In the integration proposal, Mechanics is the candidate display name for Similarity, and for the time being the initial display stays Star with Image. When Mechanics is chosen, Year is the candidate initial colour, and the colour choice is remembered per view. Changing the initial view is considered after enough survey scope is in place.

Advanced analysis, filters, a year slider and Density display are not in the first version. Existing panning, zooming, Help, keyboard operation, the list and the routes to publication links are kept, and the 3 main controls are distinguished from auxiliary ones.

The exploration state when the selected work, search and details are closed is carried over. Switching views keeps the on-screen position of the reference work, and zoom is remembered per view. The same zoom number is not assumed to mean the same look in different layouts. When moving to Mechanics from a work without a target variant, no position is fabricated; it is explained as unplaced.

### The unit of points and the target scope

One point is a surveyed ruleset/variant. Without large rule differences they are merged, with the judgement of differences following the data specification. Variants of the same work are joined by thin lines only when selected.

The whole catalog includes tools too. Games for mechanics comparison, sufficiently surveyed variants, unsurveyed works and out-of-scope items are told apart. The minimum condition for placing in Similarity is a main-rule profile that meets [the stage 1 Atlas common check table](../../games/mechanics-data-plan.md#stage-1-atlas-common-check-table). Covering all enemies and all stages is not required. Missing information is not converted into absence of features for placement.

`Mechanics mapped: n / eligible variants` and coverage counts per work are shown separately. Unsurveyed works can be reached from Star, Timeline, search and the list. Merely dimming low confidence cannot explain the reliability of placement, so the placement condition and the survey state in the details take priority.

### Feature representation and distance

The processing is as follows.

```text
Validated JSON
→ normalising the vocabulary
→ classification features + conditional relation features
→ aggregating distances per category
→ neighbours in high dimensions / 2D projection
```

Input signals and their temporal meaning, input→action, actions, collisions and interactions, role changes, state quantities and conversions, space and time, progression and termination, and scoring are used. Proper names, genre, platform, year and implementation language are not put into distances. Physical devices can become a proxy for platform, so signals and meaning are central, and the scope of adoption and weights are verified.

Not only the presence of words but normalised relations such as "condition→effect" and "state→ability" are made into features. The strings of local IDs themselves are not used for comparison; the generic classifications and relations of what they refer to are used. derived_patterns are for explanation at first, to avoid adding them twice with the original rules.

The initial concrete proposal is a set Jaccard distance per category. Gower-style mixing of numbers is a candidate for the next stage. Weights are applied after aggregating within a category, so that influence does not grow merely with the number of items. The author's original weights are Input 1, Actions 1, Interactions 1.5, Role transitions 1.5, Resource conversion 1.5, Space/Time 1, Scoring 1, Progression 1, not settled values.

Shared absence is not counted as a large number of matches. Unknown features are excluded, and the comparable amount is recorded per pair. Pairs with insufficient comparable amount are not judged highly similar. The comparability of distances between pairs whose known items differ, and the conditions for a distance matrix that can be passed to the projection, are verified in the trials.

### Mechanics display and projection

Coordinates from UMAP and the like are for exploration. They get no axis names and are used to discover neighbour candidates. Do not interpret "far = different", "blank = unexplored", "2D area = coverage" or "cluster = objective genre". Crowding in the projection is not taken as density in the original space.

Display coordinates, distances and neighbours are stored separately. The data version, feature version, weights, projection method and parameters, and seed are stored. On revision, aligning to the previous layout is considered, without confusing changes with real mechanics differences.

Overlaps are resolved with a list of selection candidates or temporary expansion. Tiny display offsets are not reflected in analysis distances. Identical features may have distance zero, while keeping them as separate works.

When groups are shown, only groups made from the original distances, not from crowding in the projection, are used, and names show tokens leaning towards the group with their rates (trial 3, plan). Groups are not genres.

### Axes

Meaningful axes are shown directly, with X/Y choices only when Axes is chosen. Candidates are Input complexity, Action directness, Automation, Risk agency, Object transformation, Resource coupling, Spatial persistence, Temporal commitment, Score/survival coupling and Hardware dependence.

Each axis has a definition, computation rule, levels or value range, evidence references and handling of unknown values. At first only 2–3 axes whose measurement specification is settled. Unknown values are not set to zero but explained as insufficient axis values. Combinations of arbitrary schema fields and continuous ratings by the agent's impressions are not introduced.

### Colour, points and information display

Position and colour are independent, with a small legend. Estimated years and ranges, and multiple platforms, are supplemented in hover and details, without losing the certainty of the chronology ledger. Input is added once a family classification can be defined. The author's original Game family and Hardware dependence are also candidates once their vocabulary and values are settled.

Points are in principle the same size. Normal, selected and search/related highlighting are told apart. Selection outlines and the like are used, not relying on colour alone. Images can use the existing display on zooming, checking overlap and performance.

PC hover shows the title, variant, year/platform and up to 3 features. On mobile the first tap selects and shows brief information, from which the details open. Hover is not required, and selection is possible by keyboard too.

The details state that the comparison is of "the main rules confirmed in stage 1", and show "this work's causal structure", "features supporting similarity", "uncertainty" and "links to evidence". The whole JSON is not put on the normal screen. Unverified explanations are not generated to fill gaps. Diagrams of role changes distinguish changes of the same individual from spawning another individual, and are made from each work's survey results.

### Similar works, comparison and search

Nearest is up to 3 other games by the original high-dimensional distance. Variants of the same game are in a separate box and do not fill the 3 slots. If the comparable amount is insufficient, the count is reduced and the reason shown. Up to 3 reasons for similarity are based on contributions to distance and confirmed structure. When a number is shown, its definition is explained, and similarity is not treated as a probability.

Two works are compared only when Compare is pressed. Shared points and differences, variants, evidence and unknowns are shown. Unknown items are not treated as differences or absence. On closing, the original selection and viewpoint are restored.

Title search selects and moves into view, and in Mechanics highlights the neighbours in the original space. The surroundings in 2D are not used as grounds for similar works. For works with several variants, a variant can be chosen, and unplaced works can still reach the existing details.

The candidates are details on the right on desktop and at the bottom on mobile. The current behaviour is carried over: opening details does not hide points, and closing returns to the exploring position.

### Future analysis measures

Coverage, Diversity, Density and Novelty are not implemented in the first version. Even computed in the original feature space, they still depend on the vocabulary, weights and survey scope.

Coverage needs a definition of the population or a reference design space. Diversity and Density distinguish the numbers of games and variants. Novelty is "the distance to surveyed past works" and does not mean novelty in the world. Uncertainty from provisional years, order within a year and gaps in the survey is kept too. Isolation in trial 3 is a neighbour distance among surveyed works that does not consider era, and is not treated as a substitute for Novelty.

### Trials before implementation and acceptance criteria

1. Check the stage 1 common check table against the profile judgements. All slots of the 523 real variants, including the initial 3 works / 6 variants, have had the second read, and all are eligible in [the per-item checks](../../games/mechanics/stage1-checks.json). The generator reads the slot judgements and adopted Pointers of these check records, and does not treat passing the JSON checks alone as placeable.
2. Confirm that the contributions to distance can be explained for several comparison pairs. A projection of a particular group of works only is not interpreted as the whole design space.
3. Before the UI, generate the features, distances and neighbours of all 523 variants offline once, and check the reasons for similarity of representative pairs against the original sources. After confirming the effects of mixed vocabulary versions and differences in record granularity (the verification below), confirm the changes in neighbours and projection when weights, seed and parameters change. Surveying all enemies and stages is not a prerequisite of this trial.
4. Generate distances, neighbours and coordinates offline with a fixed data version, and add them to the existing viewer.
5. Verify Star/Timeline, search, returning from details, variant choice, colour legends, display of unsurveyed works, PC/mobile/keyboard, reduced motion and overlapping points.

Explainable reasons for similarity and connection to evidence take priority. The visual cohesion of UMAP alone is not a success condition.

### Draft implementation contract (0.2-draft)

The following is a provisional specification for starting implementation, not verified classifications, distances or thresholds. Trials of the survey records and converter come first, and if adopted values change, the feature/projection versions are updated. The generator is made in trial 1, and the runtime implementation after the decisions of trial 2 ("Next work" at the start).

#### The contract with the stage 1 survey

The initial profile is `stage1-core-sets-v1`. The canonical source for the required slots and survey scope is [the stage 1 Atlas common check table](../../games/mechanics-data-plan.md#stage-1-atlas-common-check-table). The old proposal's `core-sets-v1` is replaced as a proposal before adoption. This is a change to the feature/profile specification, not a change to schema_version 0.1 of the canonical survey JSON.

Distances and Axes cover only the main rules in this common scope. Surveys of all enemies, all stages and all bullet patterns are not a prerequisite of the first version. The generator fixes in the manifest the confirmation of scope, the adopted record IDs / JSON Pointers and claims per slot, and the evidence for listings or absence. The canonical JSON can also store knowledge outside the scope, but all elements of arrays are not tokenised unconditionally. Scope is not narrowed between works of the same profile, and rare exceptions are not added only for heavily surveyed works.

Having carried out stage 1 on all targets, confirmation of required slots, comparability of distances and a successful projection are held as separate states. Works with unobtainable sources, unknowns or unclassified items show the reason for being unplaced, and can be reached from Star/Timeline, search and details. Going through all targets once does not guarantee placing all points.

#### Feature conversion table

From the target paths below, only records and attributes confirmed in scope by the common check table are adopted. Classification terms follow the vocabulary_version of the mechanics specification. Duplicates within a set are removed, and occurrence counts, numbers of source rows and lengths of descriptions are not turned into weights. Each token keeps the JSON Pointer and claim ID of its original record.

| Category | Target paths (in the survey record) | Content of the tokens generated |
| --- | --- | --- |
| Input | input.data.signals / mappings, actions.items | signal category, temporal_mode, signal category→action category. Physical device names are excluded from the initial distance. |
| Actions | actions.items | action category, the confirmed combination of category and continuous/automatic. |
| Interactions | interactions.data.items / object_relationships, entities.items | Per effect, directed fragments of each actor role→operation→each target role or state category, and fragments of trigger category→operation (the author's decision, tokens-0.2. The original definition making 4 elements one word was changed because mismatched role sets made 81% of all pairs d=1). Ongoing relationships are each subject role→relation→each object role. |
| Role transitions | role_transitions.items | remove_roles set→add_roles set. A token separate from the mere coexistence of roles. |
| Resource conversion | state_variables.items / conversions.items | state category, input category/roles→output category/roles, whether consumed. Reversibility is for details and not added to the initial distance. Resources that are only prerequisites are not added as conversion inputs. |
| Space/Time | space.data / time.data | gameplay_dimensions, boundary/connectivity, scrolling, camera, kind/scope of leftovers, time progression, input dependency, time manipulation category/usage, timing category. rendering is a display attribute only. Time manipulation with usage=menu (menu pause) is a menu operation and had become a proxy for platform, so it is not put into distances (the author's decision, tokens-0.3). |
| Scoring | scoring.data | main trigger category→score, main modifier category. score_survival_relation is excluded from the initial distance and placement conditions, and kept in the details with its confirmation state. |
| Progression | progression.data / termination.data | structure, advancement category, difficulty direction and target category, termination scope/outcome/category. life and run are told apart. |

The initial feature profile is `stage1-core-sets-v1`. Slots such as "classification" and "relation" are defined within the 8 categories of the common check table, and the target paths, required attributes, valid vocabulary and range of adopted records are recorded in the manifest. Multiple role values in Role transitions are tokenised as a set sorted in dictionary order. Interactions are split into single roles by the author's decision (tokens-0.2), making only pairs of actor role × target role (an entity has at most 5 roles, and the median number of tokens per variant is 52). No larger direct products are made. IDs, original names, platform, era and implementation names are not put into tokens.

Numerical amounts, formulas, probabilities, real cooldown values, free-text conditions, reversibility, score_survival_relation, derived_patterns and hardware_affordances are not put into the initial distance; they remain for details and comparison. This does not mean amounts and conditions are unimportant; it is because a common comparison of units and conditions is not settled.

Conditions keep the original description as material for judging whether both sides are the same rule. Initial tokens show only a match of the skeleton of relations, and do not explain "the conditions are the same too". The later `condition-sets` normalises known refs, operators and thresholds, but does not fill in by guess-parsing free text or expressions. Negation is told apart as an explicit false or removal of roles, and negative tokens are not made from unknown.

causal_relations are used as evidence for structural explanations. Relations that summarise interactions and the like via describes are not added again. A method that puts independent causal relations not corresponding to primary rules into distances is a task for the next stage. So the initial map is not a comparison covering all causal structure.

#### The stage 1 profile and conditions for adoption

The first version makes the set of variants that meet the required slots of the common check table. "The profile holds" is confirmation within the common scope of the main rules, not confirmation of all rules of the whole game. Categories get the following states.

- `known_present`: the profile's required slots are confirmed and tokens exist.
- `known_absent`: the absence or non-applicability of the slot/category is confirmed with evidence within the common rule scope of stage 1. It does not claim absence across all enemies and stages.
- `incomplete`: a required slot is unsurveyed, unknown, unclassified, or only inferred.

At first, the claims needed for each slot are limited to explicit. inferred can be used in explanations, stated as inference, but does not fill gaps for distances. Section coverage=confirmed alone is not adopted. field_coverage, claim targets, survey scope and required attributes are checked against each other. Even if an attribute for detailed explanation is unknown, it does not affect the placement condition if the profile does not adopt it. In particular, works are not excluded only because score_survival_relation, scores of all enemies, random distributions or reversibility are unsurveyed. Gaps in records such as known effects of important actions being only in free text are repaired before the profile judgement.

##### Kinds of evidence and unsettled values (the author's decision)

- Records based only on the author's statements because no source remains (PingPongDash, SPRINGING TREE, BOUNCY BALLS, ROBOT SWARM; evidence source type `author_commentary`, observation_kind `reported`) are included in placement under the same conditions as other records (the author: "include them in placement"). The implementation is unconfirmed, so the kind of evidence is shown in the details.
- Tokens are also judged per unit of evidence. If the evidence_ids of the row producing a token are only inferred (inferred/uncertain) claims, that token is not put into distances (1 timing in rRootage). Rows containing at least one explicit claim become tokens, with the inferred parts shown in the details (the VRAM state of METEORITE (PC-6001), BOOMERANG DEFENSE).
- `(unverified)` / `(inferred)` are written only in the records' free text (expression, notes, boundary_scope and so on). Free text does not enter the initial tokens, so the labels themselves do not affect distances. The classification fields of the same row (operation, target and so on) become tokens if the label only states uncertainty of an amount, an accompanying value or a variable name. Only when the label says the very thing it applies to (what target refers to) cannot be settled is the token from that effect removed. The one removed is the speed of enemies during the shot in YOU HAVE ONE SHOT (an effect of `interaction:time-freeze`, whose receiver in the decompiled code is `_temp_`).
- The generator does not change the records' schema; it picks up labels from the free text of the same rows that are tokenised, and writes the tokens removed and used under the rules above to the manifest with JSON Pointers and reasons. Rows where the decision to remove cannot be made by the wording of the rules alone are not decided automatically by the generator but listed for confirmation.

Placement candidates are researched game variants that pass the reference checks, with all 8 categories known_present or known_absent and at least one confirmed action in Actions. synthetic_example, tools, and those with an unknown target version so that the scope of claims cannot be settled are excluded. Exclusion reasons are kept as codes and explanations.

This lets candidate pairs be compared under the same profile. If conditions are relaxed, a separate profile is defined, and distances and ranks from different profiles are not mixed on the same footing. Per-pair exclusion of missing values from partial survey data is a future candidate and not implemented in the first version.

#### Distance, ranking and contribution

Let A_g/B_g be the sets of confirmed tokens of category g.

```text
union_g = A_g ∪ B_g
if union_g is not empty, d_g = 1 - |A_g ∩ B_g| / |union_g|
active_g = categories where union_g is not empty
D(A,B) = Σ(active_g) w_g × d_g / Σ(active_g) w_g
Similarity(A,B) = 1 - D(A,B)
```

Categories where neither has features are put into neither the numerator nor the denominator. If only one is empty, d_g=1. If there are no active categories, the distance is null and not comparable. Self-distance is 0. Distances are symmetric and 0–1, but the denominator of active categories varies, so the triangle inequality is not guaranteed. They are not passed unconditionally to methods that treat them as a strict metric.

The weights of the 8 categories above (1 / 1 / 1.5 / 1.5 / 1.5 / 1 / 1 / 1) are adopted provisionally, and changes are recorded in the feature manifest. The number of tokens does not increase a category's overall weight, but imbalances in the number of relations within a category are checked in the trials.

Pairs store `known_weight_fraction`, `active_categories`, `active_weight`, and each d_g with its contribution. For a stage 1 profile that holds, known_weight_fraction=1. This 1 is the confirmed range within the required slots, not the survey rate of the whole game. active_weight does not represent the reliability of a match but the range of comparison where both have features. Pairs with much absence are not shown as high confidence.

Nearest is in ascending order of D, with ties in dictionary order of game_id and variant_id. Excluding the same game, the minimum-distance variant of each game represents it, up to 3. Distances between variants of the same game are in a separate box. If candidates are insufficient, they stay insufficient. The normal UI omits numbers, showing the distance and profile only when needed.

#### Projection conditions and updating the layout

The initial UMAP uses precomputed distances, 2 components, random_state=42, min_dist=0.1, n_neighbors=min(5,N−1) (the author's decision; agreement of the 3 close works is higher than with the original trial value 15. The comparison is recorded in the trial 2 report). The library versions, all parameters and the order of candidate IDs are fixed in the manifest. These do not mean a correct look.

If N<5 or there are fewer than 3 different games, the projection is not run; Mechanics shows `Not enough comparable variants` and leads to Axes and the list. Small trials are used to check distances and explanations. Even if the conditions are met, if the independent distance structure is poor, overlaps are explained, not hidden.

The matrix is checked to be finite, symmetric with diagonal 0. Nulls are not replaced with 1 or the mean for projection. Points with non-finite coordinates or disconnection in the projection result are `projection_failed`, and unplaced even if neighbours are comparable. Projected and distance-comparable states are separated.

Isolated points are not placed artificially in the centre or at the edges to fabricate similarity. Display overlaps are expanded temporarily while keeping coordinates. Ties in Axes are treated the same way.

On revision, the old layout is aligned to by translation, rotation and uniform scaling, using shared variants whose features did not change as reference points. If there are fewer than 3 reference points, or no non-collinear reference, alignment is skipped and recorded. The amount of movement after alignment is stored, and a large movement is not asserted to be a change in mechanics.

#### Definition of the initial Axes

By the author's decision, the Axes view was removed. The measures moved to colour (Automation, Isolation), a split of Input's Discrete (Signal variety) and sorting of the Mechanics list (all measures). The history is in [DESIGN.md](../../DESIGN.md#removing-the-axes-view). Below is the record of the time.

In the review of axes (the author's decision), Role transformation types was replaced by Role swaps, which counts only changes with roles on both sides. Year (the first year of the catalog item) was added and Rule count removed. Isolation was kept. The history is in [DESIGN.md](../../DESIGN.md#reviewing-the-axes). The table below is the original definition.

The initial candidates are narrowed to the following 3 axes. The original proposal's subjective Input complexity is restated as Signal variety rather than quantified as is. The default is Signal variety × Automation. Axis values are computed independently of whether the work can be projected.

| Axis | Definition and value | Conditions for computation |
| --- | --- | --- |
| Signal variety | The number of distinct signal.category referred to by the mappings during play in the common scope. A non-negative integer. | Functional mappings in scope and the referred signals are listed. Menus and synonymous keys are not added. The same kind of signal on another device is deduplicated. 0 if confirmed automatic only. |
| Automation | The number of actions with automatic=true in the common scope / the number of functional actions in the common scope. 0–1. | Input actions of the player or controlled object and automatic functions are listed by the same splitting criteria, with automatic true/false confirmed. Enemy AI, menus and presentation are excluded. null if there are zero actions in scope, the listing is insufficient, or automatic is unknown. |
| Role transformation types | The number of deduplicated remove_roles→add_roles combinations for the main targets in the common scope. A non-negative integer. | role_transitions in scope are listed. 0 if absence is confirmed with evidence. null if the listing is insufficient or the identity of individuals is unknown. Not the number of transformations of all enemies. |

Each value keeps the scope, adopted record IDs and evidence references, and the axis name is annotated with "the main rules of stage 1". A work can be shown in Axes even if unplaced in Mechanics, as long as the axis's required slots are met. Automation depends on record granularity, so the data specification's splitting criteria are fixed and its sensitivity checked in the trials. Large values are not interpreted as merit or complexity. Other candidate axes await definition and are not offered as choices. Rule volume (rule_count) and isolation (isolation) are prototyped in trial 3, and whether to offer them as choices is decided after checking correlation and the author's decision.

The initial 3 axes concentrate on a few levels, and on the default 2 axes the 523 points pile up at 26 places (at most 128 points). So points at the same position are arranged in small circles or grids only at display time so all can be seen (the arrangement is display-only and not saved; the legend says it is not a difference of values), and selecting a point opens a list of candidates at the same position (the author's decision). Points without values on the Axes are not drawn; their count and reasons are shown in a list. The range is set from confirmed values; if all points have the same value, margins are taken around it. Changes of display range between versions are recorded. Making both chosen axes the same is allowed, with a choice among tied candidates provided.

#### Contract for generated data

Outputs are made offline from the canonical survey JSON and do not overwrite canonical data. The location is `work-star-map/data/atlas/`, split into manifest.json, variants.json, features.json, distances.json, neighbors.json and layouts.json. All except layouts.json are made in trial 1, and layouts.json in trial 2.

| File | Required information |
| --- | --- |
| manifest | format/feature/profile/vocabulary/schema/projection versions, SHA-256 of input files, generator version, order of target IDs, common survey scope, adopted record IDs/Pointers, slot judgements and claims, weights and slot definitions, seed and parameters, target count and exclusion reasons, previous version ID, alignment information, output hashes. |
| variants | game_id, variant_id, catalog_work_ids, target version, stage 1 state reached and reasons for gaps, profile state, mapped/comparable/axes_available, display year and platform with evidence references. |
| features | variant→category→token. For each token, the source record, JSON Pointer, claim ID, explicit/inferred, and duplicate mapping via describes. |
| distances | A symmetric matrix with ID order, null reasons, per-category distances and active ranges. Lazy loading of only the needed pairs into the browser is a candidate. |
| neighbors | Per variant, the top 3 of other games and a separate box for the same game. Partner variant, distance, profile, category contributions, reasons for similarity and difference, and evidence references. |
| layouts | Mechanics coordinates and projection status, Axes axis ID→value, evidence and null reason. Temporary display offsets are not saved into the canonical coordinates. |
| clusters (trial 3) | Groups version, linkage method, cut heights and minimum size, groups and members at each level (variant and game counts), characteristic tokens (rates and counts inside the group and overall), certainty, representative works, boundary works, and variants not in a group with reasons. |

The key of coordinates and distances is variant_id, the connection to works is game_id, and the connection to the existing star map is catalog_work_ids. Star/Timeline keep points for catalog items, not replaced by variant points. For works with several catalog items, the publication destination can be chosen from the details. Ambiguous correspondences are not merged arbitrarily.

The browser reads a set whose manifest version and output hashes match. Outside the versions supported by the initial implementation, with reference inconsistencies, or with missing or failed outputs, Mechanics/Axes show an error while Star/Timeline stay usable. Coordinates and neighbours of different versions are not mixed. Switching the root manifest is done last, and if generation fails the previous set is kept.

Changes of the input survey, vocabulary, slots or weights regenerate features onwards. Changing only projection parameters regenerates layouts. Changing only years, images or publication destinations updates display attributes without changing distances or Mechanics coordinates. Added/excluded IDs, changes of state and neighbours, and coordinate movement are recorded in a diff. While data is small at first, recomputing all distances is preferred, avoiding stale values left by partial updates.

#### UI state and transitions

The state has activeView, per-view camera/color, query, selectedGame/variant, compareTarget, selectionReturnSnapshot and compareReturnSnapshot. Hover information and keyboard focus are separate from selection. Operating again during a transition enters the next transition from the current display state, and old completion handlers do not overwrite a new selection.

| Operation | State kept or updated |
| --- | --- |
| Typing a title search | Updates only query. Shows candidates; does not move the selection or camera on each keystroke. |
| Confirming a search candidate, selecting a point | Saves the exploring snapshot before the first selection and updates the selection. Successive selections do not replace the snapshot. query is kept. Neighbours in the original space are highlighted. |
| Changing variant | Keeps selectedGame, query and the exploring snapshot, and updates the variant. The old variant's neighbours are cleared and fetched again. |
| Changing View | Keeps query and selection, and closes a comparison if one is open. Restores the per-view camera/color, aligning the reference position only if there is a corresponding point. |
| Changing Color | Updates only colour. Coordinates, neighbours, selection and camera are kept. |
| Starting Compare | Saves the current camera and focus to a separate snapshot. Compares up to 2 variants, keeping the original selection. |
| Ending Compare | Clears compareTarget and restores the camera/focus from before the comparison. Game details are kept. |
| Closing details | Clears the selection, comparison and neighbour highlighting. Returns to the exploring snapshot from before the first selection. query is kept. If the view changed, uses a reference point restorable in the current view. |
| Manual pan / zoom | Interrupts camera transitions. Keeps the selection. The snapshot for closing is kept according to the current existing specification. |
| Escape | During a comparison ends the comparison; during normal details closes the details; when only candidates are shown, closes the candidates. |

Confirming a search for an unplaced work keeps the current view and shows `Not mapped in Mechanics` with the reason in the details. The camera does not move as if there were a point. `Show in Star` / `Show in Timeline` are offered as explicit operations. With several variants, an available variant can be chosen, but it is not silently swapped for different rules.

When only a game is confirmed in search, the currently selected variant takes priority, otherwise default_variant_id is used. The default registered is the one confirmed as standard in the sources. If the standard is unknown or there are several candidates, variant choice is offered, without guessing a standard version by closeness or ID order.

On mobile the first tap selects and shows brief information, with `Details` opening the details. Tapping blank space closes the brief information and keeps the current camera. A mere end of hover does not clear the selection. Tapping overlapping points opens a candidate list, rather than making only the topmost point selectable.

#### Rules for generating colours and explanations

Year uses a continuous colour based on the adopted year range of the whole catalog, shared by all, and the colour range does not change with view switching or search. The fixed year range and colour stops are recorded in the manifest. Year ranges are coloured by the start year, with the rule and range shown in the legend and details. Estimated and revision fallbacks are annotated in hover/details. Unknown years are neutral grey, and estimated years are not treated as unknown.

Platform uses the platform actually applying to the target variant. Several get a dedicated `Multiple` colour, unknown gets `Unknown`. A stable colour mapping is saved per display version, and when there are many items the legend can be opened to check. A variant is not painted with all ports of the whole game.

Input classifies signals: `Discrete` (press/release/hold/discrete_direction), `Continuous` (absolute_position/relative_motion/analog_value), `Gesture` (path/gesture/tap_frequency), `Mixed` for several families, `Automatic only` for confirmed no input, and `Unknown` for unknown. Continuous action by hold is not equated with continuous signals. If there are unclassified terms, Unknown with the reason is shown.

Image uses the existing palette, telling apart white for images lacking chromatic colour and grey for images not fetched. None is a common neutral colour. Each colour mode has a legend showing its current meaning, and confidence is not doubled up as colour.

Reasons for similarity are generated as set phrases from shared tokens and category contributions. Only categories with positive shared tokens are candidates, and up to 3 are chosen by weighted sharing, fixed category order and token order. Shared absence is not made a "shared mechanic". Tokens that do not adopt conditions or quantities are explained as "the skeleton of relations is shared", not written as completely identical.

Differences are confirmed tokens on one side only, and unknowns are shown separately by survey state. Compare does not put unknowns into Distinct. Each element of causal diagrams and explanations can lead to the original record and evidence. Unverified example work names or the author's intentions are not generated freely. Local contributions to distance are not confused with explanations of the UMAP coordinates themselves.

#### Survey scope, performance and accessibility

The supplementary information shows the fixed number of target games, the number of games by stage 1 state reached, the number of variants found, the number with the profile holding, the number successfully projected, and exclusion reasons. For unsurveyed works the number of variants itself is unknown, so the number of games in the whole catalog is not used as the denominator for eligible variants. A coverage table by era/platform is shown folded, so that bias towards eras and machines whose code can be read can be checked. For works on several platforms, the rule for double counting is noted.

The targets of initial performance verification are up to 2,000 variants, PC 1440px, mobile 390px/320px. This is a test scale, not a measured supported limit. Distance computation and projection are not done in the browser. Not all points become DOM every frame; only what is on screen is drawn, and image loading is limited to the visible range. When crowded, labels other than selection and hover are omitted.

With a fixed test environment, provisional targets are a p95 frame interval of 33ms or less during continuous panning, and p95 of 200ms or less from selection to showing the details (with local data already loaded; transition animation time is separate). If not met, the amount of images and labels is reduced and the results and conditions recorded. Loading huge pair data in full is not a condition of the initial display.

All points can be reached by keyboard from search, the list, variant choice and Nearest. Targets are not hidden in the canvas alone, and selection information is presented in the DOM with appropriate reading aloud. Ending details/Compare returns focus to where it started. Outlines and text are used besides colour, and reduced motion switches instantly. Existing Help keys are not duplicated, and new shortcuts are registered in the list when implemented.

#### Fixed examples for verification and acceptance criteria

The following are checked with synthetic data. synthetic_example is allowed only through a test-only entry point, without lifting the restriction of production generation to researched.

| Case | Expected result |
| --- | --- |
| The same feature set under the same profile | Distance 0. Matches even with different IDs, and variants of the same game go in the separate Nearest box. |
| Sets {a,b} and {b,c} within a category | The category's distance is 2/3. Adding duplicate tokens does not change the value. |
| A known empty set on one side only | The category's distance is 1. Empty on both sides is not put into the denominator. |
| Unknown set, required slot unconfirmed | Not converted into known_absent, and excluded from profile candidates. Not confused with the state of having gone through all targets. |
| Only details of all stages and enemies or score_survival_relation unsurveyed | Placeable if the common check table holds. The gaps in details remain in the display. |
| Adding only out-of-scope enemy AI, exceptions or details | The stage1 profile's features, distances and Axes do not change. |
| A known effect such as movement only in free text with empty effects | Not counted as a confirmed required slot; returned for record repair. |
| Changing only local IDs of actions, roles and the like | Features, distances and ranks do not change. |
| Changing only platform, year, original name or image | Distances and Mechanics coordinates do not change. |
| Adding and removing roles in reversed directions | Different tokens. Also told apart from mere coexistence of roles. |
| An effect and its describes summary | Not added as two independent features. |
| Unknown Axes value, confirmed zero automatic actions | The former is null/unplaced, the latter has Automation 0. |
| Changing the number of variants, colour, search or comparison | Camera and focus are restored following the state transition table above. |
| Version/hash mismatch of outputs, projection failure | The new views show the reason, without spreading the effect to the existing Star/Timeline. |

Structural checks cover JSON, references, evidence targets, vocabulary, manifest/hash, matrix symmetry and value range, removal of game duplicates from neighbours, and axis computation. Browser checks include PC/mobile, crowded points, unplaced works, keyboard, chains of selection, switching midway, closing and reduced motion.

The vocabulary_version of records is mixed (0.2 in 471, 0.3 in 39, 0.1 in 13 records). Values added in 0.3 (roles source/force_field/shield/breaker, relations linked_to/follows, state classes force/load, modifier visibility) appear only in records rechecked in 0.3, so the trials check whether the same structure becomes a different token or goes missing because of the version difference. The countermeasure (comparing with added values mapped to broader values, rechecking the relevant records and so on) is decided after seeing the results, and recorded in the manifest.

Record granularity also differs greatly by work (the number of main rows has a median of about 22 and a maximum of 93). Set Jaccard tends to put coarse records close to each other, so whether the neighbours among records with few rows can be explained by reasons for similarity is checked.

The trials check the shared and differing reasons of representative pairs against the original sources. They report the overlap of the top 3 neighbours when weights change by ±20%, and the agreement rate between neighbours in the original space and 2D neighbours over several seeds. Numerical pass thresholds are decided after trials on representative data, without claiming correctness by arbitrary thresholds.

### References

- [The specification of the existing star map](../../README.md) and [its design decisions](../../DESIGN.md).
- [UMAP parameters](https://umap-learn.readthedocs.io/en/latest/parameters.html): local and global structure and projection parameters.
- [Clustering with UMAP](https://umap-learn.readthedocs.io/en/latest/clustering.html): the limits of interpreting crowding and separation in a projection.

## Atlas trial 1 report: features, distances, neighbors

The report of trial 1 under "Next work" in [the extension plan](#aba-games-atlas-viewer-extension-plan). With the `stage1-core-sets-v1` profile, the feature tokens, distances and neighbours of the 523 real variants were generated offline. Projection, Axes and UI are not included. All points to confirm have been decided by the author ("Points for the author to decide" at the end).

This report is a work record of a viewer derived from the KB, not a source that settles the mechanics of individual games. Below, "fact" marks values counted from outputs and records, "interpretation" the agent's reading, and "unsettled" what has not been decided.

### Course of work

1. The first generation (feature version `tokens-0.1`) showed that with a definition making the whole role set of Interactions one word, the heaviest category became an almost uniform penalty. Also, 2 were excluded because of ID mix-ups in the check records.
2. The author's decisions:
   - **Change the Interactions token definition to option (d).** Split role sets into single roles, and split the combination of actor, trigger, operation and target into 2 skeleton fragments (`actor role|operation|target`, `trigger|operation`). The feature version was raised to `tokens-0.2`.
   - **Fix the ID mix-ups in the check records.** After rechecking the relevant slots of BREED C and CATAPULT in the original sources, the record_ids of [the per-item checks](../../games/mechanics/stage1-checks.json) were fixed.
   - **Treat the ports with a different game_id (Noiz, Noiz2) as classified in the registry.**
3. The figures below come from the `tokens-0.2` outputs reflecting the decisions. The first values are gathered in "Comparison with the first run (tokens-0.1)". Later, by the author's decision in trial 2, menu pause was removed from tokens (`tokens-0.3`) and the actions of 4 works were split on the record side. The current outputs are tokens-0.3, with the changes recorded in [the trial 2 report](#trial-2-reflecting-the-decisions).

Weights, the profile and the token definitions of other categories were not changed from the plan.

### Trial 1: outputs and reproduction

```sh
python3 work-star-map/scripts/build-atlas.py      # generates the 5 files of data/atlas/ (standard library only, a few seconds)
python3 work-star-map/tests/atlas-build.py        # fixed examples on synthetic data and structural checks of the outputs
python3 work-star-map/scripts/analyze-atlas.py    # the tallies of this report (per category, vocabulary versions, granularity, weights ±20%)
```

- `work-star-map/data/atlas/`: manifest.json, variants.json, features.json, distances.json, neighbors.json (about 20MB in all). Generating twice from the same input gave the same output (deterministic). The viewer does not read them yet.
- Input: 523 canonical survey JSON records, the per-item checks, [the vocabulary](../../games/mechanics/vocabulary.json), registry, schema, and `data/works.json`. For all 523, the record's actual hash matched `record_sha256` in the check records. The canonical survey JSON was not rewritten.
- The reference checks applied `validate` of [scripts/check-game-mechanics.py](../../scripts/check-game-mechanics.py) to each record (all passed).
- Outputs and changes are not committed.

### Counts generated and placement candidates (facts)

| Item | Count |
| --- | --- |
| variants (all in the check records) | 523 (509 games) |
| placement candidates (8 categories known_present/known_absent, a confirmed action in Actions, reference checks passed) | **523** (509 games) |
| excluded | 0 |
| records with only the author's statements (PingPongDash, SPRINGING TREE, BOUNCY BALLS, ROBOT SWARM) | all 4 are placement candidates (as the author decided), told apart by `author_statement_only` in variants.json |

#### Fixing the check records (the author's instruction)

| variant | slot | Before | After | Recheck in the original source |
| --- | --- | --- | --- | --- |
| BREED C `web-d9eee26c-standard` | main_interactions | `small-group-penalty` (the ID of a scoring event in the same record) | `small-group-press` | main.js: a tap on a group of fewer than 4 calls `addScore(-tec)` and `addGrid()` twice, and a tap outside the board also calls `addGrid()` twice. Matches the content of the record row. |
| CATAPULT `web-b1bc7390-standard` | same_instance_changes | `bar-passed` (the ID of a state variable in the same record) | `bar-reward-spent` | main.js: a bar adds `passedCount*10` only once on passing and becomes `isPassed`, and also becomes `isPassed` when the ball rides it. Matches the record's role change (losing `target`). |

A record of the fix and recheck was appended to the end of `reason` of both slots. The records themselves were not changed, so `record_sha256` stays. After the fix, the mechanics checks (524 records) passed. Only the Atlas manifest had fixed the hash of the check records, and it was regenerated.

### Tokens removed by evidence rules (the same as `tokens_excluded` and `label_rows` in the manifest)

| Rule | Target | Tokens removed |
| --- | --- | --- |
| The row's evidence is only inferred claims | rRootage GW `/time/data/timing_dependencies/0` (claim c32 inferred) | `timing=duration` |
| The thing a free-text label applies to cannot be settled (the author's decision) | YOU HAVE ONE SHOT `/interactions/data/items/4/effects/0` (time-freeze, receiver `_temp_`) | from this effect, `interaction=projectile\|modify_state\|state:speed`, `interaction=weapon\|modify_state\|state:speed`, `trigger_op=timeout\|modify_state` |
| Classification value is null (unknown values are not tokenised) | lineart persistence scope, difficulty direction (UD CAVE, HEAD RUSH, Suzuri, Comraid, METEORITE) | 6 tokens |

- Matches the counts given in the extension plan (1 timing row in rRootage, 1 effect in YOU HAVE ONE SHOT). The VRAM state of METEORITE (PC-6001) and BOOMERANG DEFENSE remained because they contain explicit claims.
- Free-text labels are in the effect formulas of actions in REV GRAV, VISITAN and YOU HAVE ONE SHOT, the notes of rRootage PSY, and the boundary_scope of REV GRAV. Only the 1 effect above was removed.
  - The notes of rRootage PSY (intent and frequency unconfirmed) and REV GRAV's boundary_scope (whether objects that flow away cycle is unconfirmed) are explicitly kept in the generator's decision table, matching the decision (only 1 is removed).
  - Labels in actions' effect formulas were kept, following the wording of the rules, because action tokens do not use effects.
  - If a new label not in the decision table appears, the generator stops.
- The 6 null classification values are rows whose direction is written as "differs per target", "unknown whether it changes during a run" and the like, removed as unknown values. Other tokens remain in each variant's Progression/Space-Time, so placement was kept (question 3).

### Implementation interpretations (where the plan's conversion table was made concrete)

Implementations the agent chose where the plan's wording did not decide. All are recorded in `token_definitions` in the manifest.

1. **Slots with empty record_ids** adopt the whole array of the selected Pointer. When not empty, it is checked that they match all IDs of the array.
2. **Slots confirmed with an empty array** (3 conversions, 1 score modifier) were treated as known_absent.
3. **When a row has no `evidence_ids`**, claims whose targets include the row or an ancestor were used as evidence (12 variants, 21 places: timing/penalty rows of T PUNCH, MORTAR, GRAVELER and others; all explicit claims).
4. **Interactions (tokens-0.2)**: from one effect, `interaction=<actor role>|<operation>|<target>` is made for each actor role × each target role, plus one `trigger_op=<trigger>|<operation>`.
   - Entities without roles are `{}`, a null actor is `none`, and states use their class (`state:score` and so on).
   - Interactions with empty effects (mainly collisions leading to game end) have the operation `-`, with the interaction's own target as target.
   - Ongoing relationships are also per role, `relation=<subject role>|<relation>|<object role>`.
5. **Entity roles** use the recorded `roles` as is, without reflecting roles gained by role changes (in the first estimate, including them hardly changed neighbours).
6. **Summaries of the same kind** (an interaction summarising an interaction and the like) are not added. There are none in the real data. **Summaries across categories** (409 scoring events summarising interactions, 320 conversions doing so) were kept, because the plan's table defines Scoring/Resource conversion as separate categories (question 1).
7. Menu pause (`time_manipulation=pause|menu`, 28 variants) was included, following the plan's table (time manipulation category/usage). Losses that do not end are `penalty=continues:<scope>`.
8. Per-slot judgements (adopted Pointer, record_ids, claims, scope) are put in each variant of features.json rather than the manifest (to keep the manifest light).

### How each category works (facts and interpretation)

| Category (weight) | Distinct tokens | Share of all pairs with d=1 | Share of top-3 neighbours with d=1 | Median d of top-3 neighbours |
| --- | --- | --- | --- | --- |
| Input (1) | 91 | 0.21 | 0.03 | 0.50 |
| Actions (1) | 62 | 0.30 | 0.06 | 0.50 |
| Interactions (1.5) | 1,083 | 0.10 | 0.03 | 0.81 |
| Role transitions (1.5) | 103 | 0.98 (356 empty) | 0.69 | 1.00 |
| Resource conversion (1.5) | 393 | 0.00 | 0.00 | 0.50 |
| Space/Time (1) | 49 | 0.00 | 0.00 | 0.30 |
| Scoring (1) | 17 | 0.60 | 0.14 | 0.50 |
| Progression (1) | 77 | 0.15 | 0.03 | 0.50 |

The number of tokens per variant has a median of 52 (min 20, max 203). Distances: median over all pairs 0.773, median of the nearest neighbour 0.467 (min 0, max 0.745). Only 2 pairs between different games have D=0: Noiz Palm/Java and Noiz2 Java/PocketCosmo (treated as separate games as classified in the registry, the author's decision). 1 work has its 3rd and 4th at the same distance.

Interpretation:

- Interactions now work in judging neighbours. But the breakdown of Interactions fragments shared by top-3 neighbour pairs is `trigger_op` 42%, actor `none` (world-side processing) 19%, and the rest (who does what to whom) 39%. `trigger_op` has few kinds of words and matches easily. Fragments with actor=none include much clean-up processing such as spawning or moving things by the clock and removing them off screen (16% of all Interactions tokens). In checking representative pairs, an example was confirmed where matching clean-up brought together a pair with different play (HOARD SPOUT↔PHASERUN, below). Whether a countermeasure is needed will be given as material together with the neighbours and projection of trial 2 (question 5).
- The top Space/Time tokens (`time=realtime` 516, `input_dependency=independent` 509, `dimensions=2d` 501) are common to almost all works. They are matches of presence, not shared absence, so they do not break the rules, but generic matches raise closeness across the board.
- Role transitions are empty in 356, and d=1 (weight 1.5) if present on only one side. They strongly separate works with role changes from those without. Working as planned.

### Mixed vocabulary versions

Facts:

- The 523 candidates are 471 in 0.2, 39 in 0.3 and 13 in 0.1.
- 29 records (137 tokens) have values usable only in 0.3 appearing in tokens: relations `linked_to`/`follows`, roles `source`/`force_field`/`shield`/`breaker`, states `force`/`load`, modifier `visibility`.
- Among the top-3 neighbours of 0.3 records, 9/117 = 0.077 are also 0.3, about the same as the base rate 0.073. No clustering by version is seen.
- Recomputing neighbours with the 0.3-only values removed from the 29 (removing fragments from those roles and the relation, state and modifier tokens), the average agreement of the top 3 is 0.908, with 22 unchanged. 7 were swapped (IN TOW, RING BLAST, D LASER, HOLES, NS CLIMB, DARK CAVE, MAKE MAZE), one work each.
- For the 13 records in 0.1, 30.8% of their top-3 neighbours are also 0.1 (base rate 2.3%; 20.5% in tokens-0.1). The bias is concentrated in springcar, lineart and piyopoyon (works on the same common library) and the set of SPRINGING, IN AND OUT and GRAVITY BOMB. The 0.1 records use none of the state classes added in 0.2 (orientation/mode/level/configuration).
- Whether 0.2 records have structures that should use 0.3 values recorded with other values cannot be judged without rereading the records (unsettled). There were 0 pending classifications in all records.

Interpretation:

- The effect of the values added in 0.3 is small and local.
- For the bias of 0.1, the vocabulary version overlaps with the same survey batch and common library, so the cause cannot be separated. The bias strengthened in tokens-0.2 probably because works on the same library tend to share the same clean-up fragments (unverified).
- No countermeasure has been chosen (question 2).

### Differences in record granularity

Facts:

- The number of rows that produced tokens has a median of 35 (max 125). This is counted differently from the extension plan's "number of main rows (median about 22, max 93)" (here mappings, state variables and each effect are included).
- The rank correlation with the nearest-neighbour distance is 0.102 for token count and 0.011 for row count. The median nearest-neighbour distance is 0.444 for records in the bottom quarter of token count and 0.484 for the top quarter.
- Of the top-3 neighbours of records in the bottom quarter of token count, 64% are also in the bottom quarter (base 25%).

Interpretation: set Jaccard does not put coarse records uniformly close. But it tends to choose coarse records as each other's neighbours. In checking a representative pair (LONG EDGE WINS↔MAGNETIC ACTION), the closeness between small records was explained by generic tokens (arrow keys, fixed screen, stages), not by similar play content.

### Checking representative pairs (going back to the original sources)

For each pair, the shared tokens and main differences were checked against the original sources via the records' Pointers. The original sources are code kept in `sources/mechanics-stage1-survey.json` and `sources/mechanics-evidence.json`, or READMEs quoting the author's statements. D and d are tokens-0.2 values (tokens-0.1 in parentheses).

| Pair | Kind | D | Interactions d | Reasons shared (top) | Result of checking |
| --- | --- | --- | --- | --- | --- |
| WallAll ↔ SKI GAME | close, records with few rows | 0.173 (0.243) | 0.50 (0.88) | moving by mouse position, scoring every time over time, rising speed, run ends on collision, fixed screen | Both as in the code. WallAll does `score++` every frame and wall speed is `5+score/100`. SKI GAME does `score++` per scroll step and `scrollVel+=0.001`. In tokens-0.1, walls with the same function did not match as `{hazard}` and `{hazard+obstacle}`, but in tokens-0.2 `hazard` is shared. |
| PAKU PAKU ↔ THUNDER | middle distance, records in 0.1 and 0.3 | 0.369 (0.406) | 0.57 (0.80) | tap to reverse direction with automatic movement, scoring with a multiplier on collecting, a role that becomes dangerous, ending on collision, movement along one horizontal line | Matches THUNDER's code (`vx*=-1` on `input.isJustPressed`, `addScore(multiplier)` and `multiplier++` on collecting a star, lightning hit-tested when `isActive`). A structurally meaningful closeness. |
| LONG EDGE WINS ↔ MAGNETIC ACTION | records with few rows | 0.376 (0.384) | 0.80 (0.83) | continuous movement by arrow keys, fixed screen, stages, run ends on collision | The shared tokens match the code. But the play differs greatly, "absorb by hitting with the long side" versus "avoid converging enemies", and the closeness comes from generic tokens. Scoring is empty in both and excluded from comparison (per the rules). It hardly moves in tokens-0.2 either. |
| BOUNCY BALLS ↔ DIE IN EXTENDING | a record with only the author's statements | 0.383 (0.409) | 0.83 (1.00) | arrow-key movement, lives (the run continues), scoring on collecting, difficulty rising over time, a role change becoming dangerous after appearing | BOUNCY BALLS matches the author's statement (quoted in the README). DIE IN EXTENDING matches the code (bullets are hit-tested 30 frames after appearing, `difficulty` increases over time and decreases when hit, lives `left`). DIE IN EXTENDING's bullets have the empty base role `{}` and gain `hazard` by a role change, so the contact fragments still do not match. |
| LEVITATION ↔ FRACAVE | a pair that newly became nearest in tokens-0.2 | 0.443 | 0.33 | bouncing off flowing terrain, each time scoring, changing speed and position, ending off screen | Matches both codes (LEVITATION does `addScore(multiplier)` and `vel.y*=-1.5` on landing on a platform; FRACAVE reflects and does `addScore(1)` on hitting a wall). A reasonable closeness. Part of what is shared (spawning new terrain, removing terrain off screen) is clean-up processing. |
| HOARD SPOUT ↔ PHASERUN | a pair that newly became nearest in tokens-0.2 | 0.538 | 0.42 | spawning collectibles and hazards by the clock, moving them, removing them on timeout or off screen, updating time, direction and size states | Most of what is shared was world-side processing with actor `none` and `trigger_op`. The HOARD SPOUT record also makes the actor null for contact with the ship. The play (sucking in sparks of the same colour and growing / switching phase to pass obstacles and take coins) differs. **An example of apparent closeness from partial matches.** |
| The Kibasen ↔ inoutcar and others | the most isolated work | 0.745 | — | weak sharing | The top 3 (inoutcar, CHARGE SEVEN, rRootage) are all around 0.75, not distances that can be called neighbours. Not grounds to read isolation as "different"; it shows few works are available for comparison. |
| GROWTH ↔ CONSOMATON | far | 0.987 | 1.00 | only `time=realtime` and `input_dependency=independent` | One is a 1D action that advances sideways automatically while growing only during hold (the record's action effect formula). The other is a puzzle of writing 3×3 rewriting rules (the README summary). Being far is reasonable. |

Interpretation:

- In every pair, the reasons shared matched the original sources. No mistaken sharing was found.
- In tokens-0.2, pairs confirmed to share structure came closer, and pairs confirmed to differ in play hardly moved.
- On the other hand, some pairs came closer through matching clean-up processing (HOARD SPOUT↔PHASERUN). In tokens-0.2, 15 works had their 1st nearest neighbour replaced from outside the first run's top 3.

### Overlap of the top 3 neighbours when weights change by ±20%

Each category's weight was set to 0.8× and 1.2× one at a time, and the sets of the top 3 other games were compared (average over 523).

| Category | ×0.8 average agreement / set unchanged | ×1.2 average agreement / set unchanged |
| --- | --- | --- |
| Input | 0.941 / 0.822 | 0.932 / 0.797 |
| Actions | 0.929 / 0.792 | 0.938 / 0.816 |
| Interactions | 0.951 / 0.855 | 0.960 / 0.885 |
| Role transitions | 0.967 / 0.904 | 0.971 / 0.916 |
| Resource conversion | 0.944 / 0.832 | 0.948 / 0.845 |
| Space/Time | 0.957 / 0.876 | 0.958 / 0.874 |
| Scoring | 0.912 / 0.742 | 0.936 / 0.811 |
| Progression | 0.936 / 0.811 | 0.939 / 0.820 |

Interpretation:

- Average agreement is 0.91–0.97; in every category only about one work is swapped.
- In tokens-0.1, moving the Interactions weight hardly changed neighbours (because d≈1 uniformly). In tokens-0.2 it has as much effect as other categories.
- No pass threshold was set, as in the plan.

### Comparison with the first run (tokens-0.1)

| Measure | tokens-0.1 | tokens-0.2 |
| --- | --- | --- |
| Placement candidates | 521 (before fixing the check records) | 523 |
| Distinct Interactions tokens | 1,906 | 1,083 |
| Interactions d=1 (all pairs / top 3) | 0.81 / 0.44 | 0.10 / 0.03 |
| Median nearest-neighbour distance | 0.492 | 0.467 |
| Set-unchanged rate with Interactions weight ±20% | 0.92–0.93 | 0.86–0.89 |

At the time of tokens-0.1, 4 options (a)–(d) for handling role sets were estimated for the work.

- (a) Remove `target` from role sets: d=1 for 0.79 of all pairs, hardly effective.
- (b) Split roles one by one: 0.62.
- (c) Include roles gained by role changes: 0.81, hardly effective.
- (d) (b) plus splitting into 2 fragments: 0.10. Adopted.

### Trial 1: points for the author to decide

1. **Summaries across categories**: is the current handling, putting scoring events and conversions that summarise interactions into Scoring and Resource conversion as separate tokens, acceptable? → **The author's decision: as it is (option A).** In estimates, removing the summary rows would make Scoring empty for 69 variants (fabricating absence), and removing scoring fragments from Interactions swapped about 5% of the top-3 neighbours.
2. **Measures for vocabulary versions**: the effect of the values added in 0.3 is about one work swapped in 7 of 29. Keep it as it is (recorded in the manifest), adopt a comparison mapping the added values, or recheck the 0.1/0.2 records? The bias of 0.1 has not been separated from survey batches and common libraries. → **The author's decision: as it is (option A).** A supplementary estimate: for the jsgame256 works, even in 0.2 records 89% of the top-3 neighbours are in the same group of works, so the main cause of the 0.1 bias reads as structural similarity of the group rather than vocabulary version. For the html5/mgl works, the 0.1 bias cannot be told apart from the habits of the version and batch (unsettled).
3. **Rows with null classification values**: is it acceptable to remove the 6 rows with null difficulty direction and the like and keep placement? → **The author's decision: as it is (option A).** The proposal to reclassify the 6 rows in the original sources (cycle candidates for HEAD RUSH and METEORITE, splitting UD CAVE's row, handling Suzuri's start-time setting, Comraid's direction, lineart's scope) was not taken.
4. **Size of the outputs**: about 20MB in all. Put the outputs in the repository, or keep only the generation procedure? → **The author's decision: put them in the repository.**
5. **Clean-up fragments** (a new observation, not urgent): of the Interactions shared, `trigger_op` and actor=none fragments make up 60%, and there are examples bringing together pairs with different play. Is the order acceptable: keep the definition now, and decide on a countermeasure after seeing neighbours and the projection in trial 2? → **The author's decision: that order is fine** (material to be given in the trial 2 report).

With this, all points to confirm in trial 1 are decided. The tokens-0.2 outputs are the result of trial 1, and work moves on to trial 2 (projection, Axes).

### Trial 1: files

- Generator: [scripts/build-atlas.py](../../scripts/build-atlas.py) (generator 0.2.0-trial1, feature `stage1-core-sets-v1/tokens-0.2`)
- Checks: [tests/atlas-build.py](../../tests/atlas-build.py). Checks the plan's fixed examples other than UI and Axes.
  - Identical features give distance 0. {a,b} and {b,c} give 2/3. Empty on one side gives 1; empty on both sides is not in the denominator.
  - Unconfirmed slots are excluded. Unsurveyed details alone still allow placement. Out-of-scope additions change nothing. Effects only in free text go back for repair.
  - Changes of local IDs or metadata change nothing. Directions of role changes are told apart. describes are not counted twice.
  - Evidence rules, label decisions, ID mismatches in the check records.
  - Symmetry, value range and diagonal 0 of the outputs, removal of game duplicates from neighbours, evidence Pointers of tokens.
- Tallies: [scripts/analyze-atlas.py](../../scripts/analyze-atlas.py)
- Outputs: `data/atlas/`


## Atlas trial 2 report: projection and Axes

The report of trial 2 under "Next work" in [the extension plan](#aba-games-atlas-viewer-extension-plan). From the results of [trial 1](#atlas-trial-1-report-features-distances-neighbors) (feature version `stage1-core-sets-v1/tokens-0.2`, 523 variants), the 2D projection of Mechanics (UMAP) and the values of the initial Axes were made and saved in `layouts.json`. Viewer UI changes are not included. All points to confirm have been decided by the author ("Points for the author to decide" and "Reflecting the decisions" at the end). Of the figures in the text, the sections on the projection, platforms and clean-up fragments are values before the decisions (tokens-0.2, n_neighbors=15); the values after the decisions are gathered in "Reflecting the decisions".

This report is a work record of a viewer derived from the KB, not a source that settles the mechanics of individual games. "Fact" marks values counted from the outputs, "interpretation" the agent's reading, and "unsettled" what has not been decided.

### Trial 2: outputs and reproduction

```sh
python3 work-star-map/scripts/build-atlas.py          # features, distances, neighbours (trial 1); removes the old layouts.json
UV_CACHE_DIR=<a writable place> uv run --no-project --python 3.12 \
  --with umap-learn==0.5.7 --with numpy==2.0.2 --with scipy==1.14.1 --with scikit-learn==1.5.2 \
  --with numba==0.60.0 --with llvmlite==0.43.0 --with pynndescent==0.5.13 \
  --with joblib==1.4.2 --with threadpoolctl==3.5.0 --with tqdm==4.66.5 \
  python work-star-map/scripts/build-atlas-layout.py   # projection and Axes → layouts.json, appended to the manifest
python3 work-star-map/tests/atlas-build.py            # checks of fixed examples, outputs and layouts
```

- External modules were run with fixed versions via `uv`, as the author permitted. Nothing was installed into the project's Python. The versions used are recorded in `projection.packages` in the manifest.
- Generating twice from the same input gave the same `layouts.json` (deterministic).
- `build-atlas.py` removes the old `layouts.json` when rebuilding features. Old coordinates are never paired with new distances (plan: updating the layout).
- Outputs and changes are not committed. The policy is to put the outputs in the repository (the author's decision in trial 1).

### Mechanics projection (facts)

- Matrix checks: finite, symmetric, diagonal 0 and value range 0–1 all met. No nulls were replaced.
- The conditions (N≥5, different games≥3) were met, and all 523 are `projected`. 0 `projection_failed`, and 0 overlaps at the same coordinates.
- Parameters: precomputed distances, 2 components, n_neighbors=15, min_dist=0.1, random_state=42 (the plan's trial values).
- Warnings: only 2, "no parallelism because random_state is set" and "inverse_transform cannot be used with precomputed". No warning of a disconnected graph appeared.

#### Neighbour agreement with different seeds

How much, on average, the k nearest neighbours (other variants) in the original distance space agree with the k nearest neighbours by Euclidean distance in 2D. Agreement by random choice is 0.019 at k=10.

| seed | k=3 | k=10 | k=15 | trustworthiness (k=15) | 2D neighbour agreement with seed 42 (k=10) |
| --- | --- | --- | --- | --- | --- |
| 42 (adopted) | 0.287 | 0.345 | 0.356 | 0.843 | 1.000 |
| 0 | 0.309 | 0.353 | 0.366 | 0.851 | 0.613 |
| 1 | 0.298 | 0.349 | 0.363 | 0.849 | 0.491 |
| 2 | 0.305 | 0.347 | 0.361 | 0.845 | 0.447 |
| 3 | 0.304 | 0.352 | 0.365 | 0.845 | 0.535 |

#### With different parameters (seed 42)

| n_neighbors | min_dist | k=3 | k=10 |
| --- | --- | --- | --- |
| 5 | 0.1 | 0.414 | 0.366 |
| **15** | **0.1** | **0.287** | **0.345** |
| 30 | 0.1 | 0.239 | 0.305 |
| 50 | 0.1 | 0.222 | 0.290 |
| 15 | 0.0 | 0.328 | 0.357 |
| 15 | 0.5 | 0.184 | 0.269 |

Interpretation:

- Of the 10 works close in 2D, about 3.5 are among the 10 close in the original distance. About 18 times random, but many are swapped.
- Changing the seed keeps the quality of the projection (agreement, trustworthiness) about the same, yet which works sit next to each other in 2D changes by about half.
- So, as the plan says, "the surroundings in 2D" must not be used as grounds for similar works. Nearest and reasons for similarity must come from the original distance (neighbors.json).
- Smaller n_neighbors and min_dist 0 raise local agreement. No pass threshold was set, as in the plan (question 1).

#### Overall shape and platform bias

The projection was one large mass not split into clear islands (confirmed by drawing it for the work; the image was not saved). Windows works gather at the top edge. Platform is not in the distances, so this was checked in the original distance space.

| Platform (target version) | Count | Share of top-3 neighbours on the same platform | Random |
| --- | --- | --- | --- |
| Windows | 28 | 0.64 | 0.05 |
| Flash | 113 | 0.60 | 0.21 |
| Browser | 327 | 0.93 | 0.62 |

The tokens Windows works have more than other platforms are the following (in parentheses, the count among the 28 Windows works / among the 495 others).

- `time_manipulation=pause|menu` (22 / 6)
- `termination=run|failure|resource_depleted` (24 / 89)
- `action=attack|continuous=true|automatic=false` (21 / 36)
- `time_manipulation=slow|mechanic` (15 / 4)
- `advancement=survival_time` (12 / 15)

Interpretation:

- Menu pause is almost limited to Windows works and has become a proxy feature for platform. But recomputing without this token, the same-platform rate of Windows works went only 0.64→0.62, and 95% of the top-3 neighbours of Windows works did not change.
- The gathering of Windows works comes mainly from real mechanics (continuous attack, lives, slowing within the game and so on: the structure of the long shooting games of the Windows period).
- This fits the exploration goal of showing "biases by era and platform", but whether the cause of a bias is mechanics or how records are written needs checking token by token (question 4).

### Initial Axes (facts)

The plan's 3 axes were computed independently of the Mechanics layout. For each value, the scope (the main rules of stage 1), evidence Pointers and null reasons are saved in `layouts.json`. The computation is done in the standard-library generator (`axes_for`).

| Axis | Computation | Distribution of values | null |
| --- | --- | --- | --- |
| Signal variety | The number of kinds of `signal=<category>` among Input tokens (rows with explicit claims only; synonymous keys and device differences merged) | 1: 266, 2: 200, 3: 47, 4: 9, 5: 1 (BALLOON TARGET). No 0 (automatic only) | 0 |
| Automation | Share of functional actions with automatic=true | 0: 221, 0.5: 152, 1/3: 83, 2/3: 27, 1/4: 23, others 11 | 0 |
| Role transformation types | The number of kinds of role-change tokens (0 if absence is confirmed) | 0: 356, 1: 79, 2: 67, 4: 11, 3–8: 10 | 0 |

- All 523 have values for the default 2 axes (Signal variety × Automation) (`axes_available`).
- The plan's fixed examples ("null if the Axes value is unknown", "Automation is 0 if zero automatic actions are confirmed") were added to the checks.

#### Overlapping points

Values concentrate on a few levels, so on the default 2 axes the 523 points split into only **26 places**.

| Pair of axes | Distinct positions | Most crowded positions |
| --- | --- | --- |
| Signal variety × Automation (default) | 26 | 127 points at (1, 0.5), 95 at (2, 0), 93 at (1, 0) |
| Signal variety × Role transformation types | 25 | 189 points at (1, 0) |
| Automation × Role transformation types | 37 | 145 points at (0, 0) |

Interpretation: in every pair, large numbers of points pile up on a few grid points. The plan's "choice among tied candidates" and "temporary expansion while keeping coordinates" become not auxiliary but the main operation of Axes (question 2).

#### Points to check on the record side (affecting Automation)

There are 9 actions (9 variants) called from input mappings but recorded `automatic=true`.

- THUNDER's turn, HAVE IT COMING's fire, CATE P's turn, PIZZA ARROW's release, M JAMMING's jam, STAR EATER's drift, Wok's tilt-pan, SEA VS ISLAND's dig, TOSSED HUMANS SPLIT OVER's place-wall.
- THUNDER merged the tap and the automatic reversal at the wall into one turn, so its Automation is 1.0. By the data specification's splitting criteria ("when automatic and direct-input triggering differ, they are separate actions"), it is a candidate to split.
- But there can also be correctly recorded cases, such as input deciding a position and the thing moving automatically (unsettled) (question 3).

### Material carried over from trial 1: clean-up fragments

In trial 1 it was decided that "the clean-up fragments (`trigger_op` and world-side processing with a null actor) are decided after trial 2". The current state (tokens-0.2) was compared with removing them.

| Handling of Interactions | Agreement of top-3 neighbours with current | Interactions d=1 (all pairs) | HOARD SPOUT↔PHASERUN | LEVITATION↔FRACAVE | LONG EDGE WINS↔MAGNETIC ACTION |
| --- | --- | --- | --- | --- | --- |
| Current | — | 0.10 | 0.538 | 0.443 | 0.376 |
| Remove actor=none fragments | 0.932 | 0.11 | 0.557 | 0.427 | 0.400 |
| Remove trigger_op | 0.919 | 0.41 | 0.540 | 0.468 | 0.376 |
| Remove both | 0.850 | 0.54 | 0.630 | 0.474 | 0.419 |

Interpretation:

- Removing only one hardly separates the example of apparent closeness (HOARD SPOUT↔PHASERUN).
- Removing both separates them, but Interactions d=1 goes back to 54%, bringing back half of the "uniform penalty" problem solved in trial 1.
- How the record is written is also involved in HOARD SPOUT's closeness: the record makes the actor null even for contact with the ship.
- Rather than removing by kind of fragment uniformly, it is considered more sensible to keep the current state and review how records are written (question 5).

### Trial 2: points for the author to decide

1. **Projection parameters**: keep the plan's trial values (n_neighbors=15, min_dist=0.1, seed 42)? If local agreement takes priority, n_neighbors=5 or min_dist=0.0 does better (0.414 / 0.328 at k=3, against the current 0.287). Either way, adjacency in 2D changes by half with the seed. → **The author's decision: n_neighbors=5, min_dist=0.1 (option B).**
2. **Overlap in Axes**: on the default 2 axes, 523 points overlap at 26 places (at most 127). Which of the following should the viewer implementation take? → **The author's decision: (a) and (b) together.** Arrange points at the same position only at display time so all can be seen, and selecting a point opens the list of candidates at the same position.
   - (a) Handle with a list of tied candidates and temporary expansion, as in the plan
   - (b) Only at display time, spread the points at the same grid point slightly (coordinates not saved)
   - (c) Change the default pair of axes (but every pair has large overlaps)
3. **The 9 actions with automatic=true called from input**: as KB maintenance, check them in the original sources and, if needed, split them into input-triggered and automatic actions, or leave them as they are? → **The author's instruction: check.** The results of checking the original sources are in the section "Results of checking the 9". → **The author's decision: fix.** The 4 that do not fit the splitting criteria were split ("Reflecting the decisions").
4. **Tokens that proxy platform**: menu pause (`time_manipulation=pause|menu`) is held almost only by Windows works. Its effect on neighbours is small (95% of the top-3 neighbours of Windows works unchanged). Keep it in tokens, or remove usage=menu from distances in line with the plan's "menu operations are out of scope"? → **The author's decision: remove** (tokens-0.3).
5. **Clean-up fragments** (carried over from trial 1): is it acceptable to proceed with the current state (tokens-0.2), with ways of writing records like HOARD SPOUT's (making contact with the ship actor=null) becoming a separate candidate for KB maintenance? → **The author's decision: proceed as it is, with reviewing the record as a candidate.** Registered under "Verification and coverage" in the [BACKLOG](../../../BACKLOG.md).

#### Results of checking the 9

By the triggering conditions in the original sources, they fell into 2 kinds.

| Kind | Work / action | Triggering condition in the original source | Reading |
| --- | --- | --- | --- |
| Not fitting the splitting criteria (4) | THUNDER `turn` | `vx*=-1` on `input.isJustPressed \|\| condition of advancing to the edge` | The same processing fires both by input and automatically. Following the data specification's "when automatic and direct-input triggering differ, they are separate actions", a candidate to split into the input turn (automatic=false) and automatic reversal at the edge (automatic=true) |
| | CATE P `turn` | `(ticks && input.isJustPressed) \|\| !player.pos.isInRect(9,9,82,82)` | Same as above |
| | PIZZA ARROW `release` | `input.isJustReleased \|\| arrow.x > 90` | Same as above (releases on letting go, or automatically when drawn to the end) |
| | M JAMMING `jam` | `input.isJustReleased \|\| robot.radius > 50` | Same as above (fires on letting go, or automatically when the radius reaches its limit) |
| As defined (5) | HAVE IT COMING `fire` | Fires automatically by the clock while the pointer's y<.7. The interval and bullet speed change with y | Input sets conditions and amounts, not the triggering |
| | STAR EATER `drift` | Always advances automatically, 1.8× speed during hold | Input only changes speed |
| | Wok `tilt-pan` | Tilts automatically from the pan's horizontal speed (`pan.deg -= pan.vel.x*0.005`) | Input is movement, and the tilt is its result |
| | SEA VS ISLAND `dig` | During the game, digs the cell under the mouse every frame (no button needed) | Input only decides the place |
| | TOSSED HUMANS SPLIT OVER `place-wall` | Every 11 frames, places a wall at the mouse position at that time | Input only decides the place |

Splitting the 4 that do not fit the splitting criteria changes Automation as follows (estimate; records unchanged). THUNDER 1.0→2/3, CATE P 2/3→2/4, PIZZA ARROW 2/3→2/4, M JAMMING 2/3→2/4. Whether to fix is the author's decision (repairing the records, as KB maintenance, involves a second read of the original sources and updating the check records).

After these decisions, the viewer implementation (adding the Mechanics/Axes views) proceeds.

### Trial 2: reflecting the decisions

#### Repairing records (KB maintenance)
In the canonical survey JSON of THUNDER, CATE P, PIZZA ARROW and M JAMMING, actions that fired both by input and automatically were split.

- The input-triggered side keeps the original ID with `automatic=false`, with conditions limited to the input part (mapping references unchanged).
- The automatic side was added as a new action (`turn-at-edge`, `turn-at-wall`, `release-at-limit`, `jam-at-limit`, `automatic=true`) with the same effects.
- The original claims (THUNDER's `c15` included the decision at the time, "do not split into separate actions by direction difference") were rewritten to the facts of the input side, and a new claim `c-split-20261023` (explicit, the relevant lines of the original source) was added as the evidence for the automatic side.
- `record_sha256`, the record_ids/claim_ids of functional_actions and the confirmation reasons in the per-item checks were updated, and a note on the repair was added to each work's README. The mechanics checks (524 records) passed.
- Automation became 1.0→2/3 for THUNDER and 2/3→1/2 for CATE P, PIZZA ARROW and M JAMMING.

#### Token definitions (feature `tokens-0.3`)
No tokens are made from time manipulation with usage=menu (menu pause). 28 variants apply (22 of them Windows works). Pause in the rules (`pause|mechanic`) remains. The share of top-3 neighbours on the same platform for Windows works went 0.64→0.62.

#### Projection (projection `umap-precomputed-0.2`)
n_neighbors=5, min_dist=0.1, random_state=42. All 523 were projected, with only the same 2 warnings as before.

| seed | k=3 | k=10 | k=15 | trustworthiness (k=15) | 2D neighbour agreement with seed 42 (k=10) |
| --- | --- | --- | --- | --- | --- |
| 42 (adopted) | 0.416 | 0.374 | 0.348 | 0.840 | 1.000 |
| 0 | 0.428 | 0.369 | 0.347 | 0.835 | 0.618 |
| 1 | 0.439 | 0.368 | 0.350 | 0.844 | 0.660 |
| 2 | 0.438 | 0.370 | 0.348 | 0.839 | 0.585 |
| 3 | 0.423 | 0.372 | 0.350 | 0.845 | 0.694 |

Thin arms and small chains detached from the main body form, and points nearly overlapping in 2D increase to about 30% (compared with before the decision). As the plan says, the viewer needs explanations not to read these shapes as "genres" or "unexplored areas", and temporary expansion of overlapping points.

#### Axes display (handed over to the viewer implementation)
The default 2 axes still have 26 places (at most 128 points) after the repair. Points at the same position are arranged in small circles or grids only at display time so that all can be seen. The arrangement is display-only and not saved, and the legend says it is not a difference of values. Selecting a point opens the list of candidates at the same position.

With this, all points to confirm in trial 2 are decided. Next is the viewer implementation ("Proposal for integration with the existing star map", "UI state and transitions" and after in [the extension plan](#aba-games-atlas-viewer-extension-plan)).

### Trial 2: files

- Projection and Axes: [scripts/build-atlas-layout.py](../../scripts/build-atlas-layout.py) (projection `umap-precomputed-0.1`). The definition and computation of Axes are `AXES` and `axes_for` in [scripts/build-atlas.py](../../scripts/build-atlas.py).
- Checks: [tests/atlas-build.py](../../tests/atlas-build.py). Added fixed examples of Axes (unknown is null, zero automatic is 0, confirmed absence is 0, unconfirmed input is null) and the structure of layouts (all variants, finite coordinates, reasons for nulls, manifest hashes, agreement of mapped).
- Outputs: `data/atlas/layouts.json` (new). Updated `projection`, `axes` and `counts.projected` in manifest.json, and `mapped` and `axes_available` in variants.json.


## Atlas trial 3 report: groups, group names, rule volume × isolation

The report of trial 3 under "Next work" in [the extension plan](#aba-games-atlas-viewer-extension-plan). The outputs up to trial 2 (feature `stage1-core-sets-v1/tokens-0.3`, projection `umap-precomputed-0.2`, 523 variants) were not changed. Groups (clusters) were made from the original distances, groups were named by the tokens leaning towards each group, and rule volume and isolation were computed as candidates for Axes. At the time of the report the viewer UI was not changed. All points to confirm received the author's decisions as proposed ("Reflecting the decisions" at the end). The figures in the text are values before the decisions (clusters-0.1), and the division into groups, certainty and axis values did not change after the decisions.

This report is a work record of a viewer derived from the KB, not a source that settles the mechanics of individual games. "Fact" marks values counted from the outputs, "interpretation" the agent's reading, and "unsettled" what has not been decided yet.

### Trial 3: outputs and reproduction

```sh
python3 work-star-map/scripts/build-atlas.py           # features, distances, neighbours; removes old layouts/clusters
UV_CACHE_DIR=<a writable place> uv run ... python work-star-map/scripts/build-atlas-layout.py  # projection and Axes (same as trial 2)
python3 work-star-map/scripts/build-atlas-clusters.py  # groups and trial axes (standard library)
python3 work-star-map/tests/atlas-build.py
```

- `build-atlas-clusters.py` runs on the standard library only. Groups are made from the matrix in `distances.json`, and 2D coordinates are read only to measure "consistency with 2D".
- The merge heights of average linkage were confirmed to match scipy 1.14.1's `linkage(method='average')` for all 522.
- Running the 3 generators in order twice gave matching SHA-256 for all outputs (deterministic).
- Rerunning an upstream generator removes the old `clusters.json` automatically. Old groups are never paired with new distances or coordinates.
- The new axes have values in `layouts.json`, but the manifest has `trial_axes.selectable=false`. The viewer's `mechanics.js` offers only the initial 3 axes as choices, so the display does not change. `tests/mechanics.cjs` passed after regeneration.
- Outputs and changes are not committed yet.

### Groups (facts)

How groups are made: cut average-linkage hierarchical clustering at some height (distance). Groups with fewer than 3 different games are not counted, and their members are "not in a group". Groups made only of variants of the same game are also removed by this rule.

The cut heights were set at 3 levels after looking at the distribution.

- At 0.40 or below: 15 groups or fewer, with 50 variants or fewer in them.
- At 0.70: one group of 172 variants forms, swallowing a third of the whole.

So 0.50, 0.60 and 0.65, in between, were used.

| Level | Groups | Stable groups | Variants in groups | Not in a group | Largest group (variants) | Median size |
| --- | --- | --- | --- | --- | --- | --- |
| h0.50 | 35 | 27 | 165 | 358 | 11 | 4 |
| h0.60 | 42 | 13 | 318 | 205 | 35 | 4 |
| h0.65 | 37 | 15 | 394 | 129 | 81 | 5 |

- The levels are nested. A group at a finer level is always contained in one group at a coarser level. This is saved in each group of `clusters.json` as `parent` and `children`.
- Group sizes are saved both as variant counts and game counts. Only 4 groups differ in these 2.
  - h0.60-10: 9 variants / 4 games (A7Xpg, Labyracer, Noiz2sa, PARSEC47)
  - h0.65-07: 16 variants / 6 games (the 4 above plus Gunroar and Titanion)
  - h0.65-17: 6 variants / 3 games (rRootage, Comraid, CircleCycle)
  - h0.65-23: 4 variants / 3 games (HAKOSAN, MAZTIC, soniper)

#### Certainty

For each group, the overlap of members (Jaccard) with the best-matching group was measured among groups rebuilt under the following 18 conditions.

- Moving the cut height by ±0.025 (2 ways)
- Changing each of the 8 categories' weights by ±20% (16 ways)

If the overlap was 0.5 or more in all 18, the group was "stable".

- At the fine level (h0.50), 27 of 35 groups were stable.
- The coarser the level, the less stable: 13 of 42 groups at h0.60, 15 of 37 at h0.65.
- The conditions that broke groups most easily:
  - At h0.60, "the Scoring weight" broke 9 groups.
  - At h0.65, "the cut height" broke 6 groups.
- The largest group h0.65-01 (81 variants) is unstable (minimum overlap 0.36). Its name also became broadly applicable tokens such as "scores on collision, scoring in time order" (below).

#### Consistency with 2D

For variants in groups, the share of points of the same group among the 5 nearest points was measured both in 2D (UMAP) and in the original distance. It was also compared with the share of the same group entering by chance (computed from group sizes).

| Level | 5 nearest in 2D | 5 nearest in the original distance | Chance |
| --- | --- | --- | --- |
| h0.50 | 0.417 | 0.558 | 0.009 |
| h0.60 | 0.461 | 0.591 | 0.024 |
| h0.65 | 0.530 | 0.642 | 0.055 |

- Fact: in 2D too, 40–50% of the 5 nearest points were of the same group. This is 75–83% of the values in the original distance, far higher than chance.
- Interpretation: groups appear roughly clustered in 2D too, so the proposal to draw them as faint areas in Mechanics holds. But around half the points have points of another group nearby. Area outlines should allow overlaps.

#### Boundary works

- Boundary works were defined as "works that are on average closer to the members of another group than to the members of their own group" (negative silhouette).
- Counts: 2 of 165 at h0.50, 29 of 318 at h0.60, 71 of 394 at h0.65.
- A change during the trial: originally it was "works whose single closest work outside the group is closer than the average distance within the group". With that definition, for example, all 20 works of h0.60-03 became boundary works, so it was changed.

### Group names (facts and checks)

Rules for names:

- Choose up to 3 tokens held by 60% or more of the group's games, with a large difference between the share inside and outside the group.
- Shares are counted per game. A work with many variants (Gunroar's 4 and so on) counts as one work.
- Up to 1 per category. At first the top 3 were all restatements of the same input (for example `signal=hold`, `signal>action=hold>move`, `action=move|continuous=true|automatic=false`), so this limit was added during the trial.
- Even with the limit, Input (`signal>action=…`) and Actions (`action=…`) state the same fact in different categories, so many groups have both in their names: 20 of 35 groups at h0.50, 19 at h0.60, 17 at h0.65.

For group cards, the following values were also saved.

- Tokens held by all
- Split tokens (held by 30–70% of the group's games)
- Representative work (the work with the smallest average distance within the group)
- Boundary works

#### Checking in the original sources (4 groups and the largest group)

The record rows behind the name tokens were opened to see whether the names correctly state the members' rules.

**h0.60-03 (20 works, stable). Name: hold to move / continuous, input-driven movement / the player changes the score**

- Looked at the records of TAPE J, KITE, SUB JUMP, STOMPSHELTER, LAVA SURFING and ROTATING TUNNEL. All have mappings and actions that "move the ship continuously while held", and the name is correct.
- Differences not in the name:
  - whether what is moved is position or speed (speed in KITE, radius in ROTATING TUNNEL)
  - what happens on release
- Interpretation: tokens drop conditions and quantities, so they mean no more than "the skeleton of operation is the same". An example where the plan's wording "the skeleton is shared" is needed.

**h0.60-06 (15 works, stable, minimum overlap 0.82). Name: scores on timeout / the world moves positions / hold**

- Looked at the scoring events of BAROLL, TWIN JUMPERS, FLOATER, TILTED, GRAVITY DRIFT and EXPAND BOXES. trigger.category is `timeout`, but the content was "adding points every frame by scroll amount, distance or survival time" (`1 every frame`, `scrollSpeed`, `multiplier`).
- Fact: in this group the vocabulary's `timeout` is used in the sense of "periodic scoring over the passage of time". The current `tokenText` shows "Score on timeout", which reads as scoring when time runs out.
- Unsettled: the record values were not changed. Whether to change the display wording (for example "scores over time or distance (timeout)") or to clarify the vocabulary's definition needs the author's decision.
- The second name (the world moves positions) is held by 93% of the group, but its meaning is broad. EXPAND BOXES does not have it.

**h0.65-07 (6 works / 16 variants, stable, minimum overlap 0.89). Name: ends when the remainder (life) runs out / hazards reduce the remainder / the target role is removed**

- Looked at the end conditions and hit records of A7Xpg, Labyracer and Gunroar (4 variants). All are "being hit reduces `left`/life, and it ends below 0", and the name is correct.
- The members are A7Xpg, Gunroar, Labyracer, Noiz2sa, PARSEC47 and Titanion.
- Interpretation: a group of freeware for Windows gathered around lives, a structure rare in the browser one-button works. Differences in the author's production environment and period may show in the rules too (the intent of production has not been checked).

**h0.60-30 (4 works, stable, minimum overlap 1.0). Name: the world moves hazards / camera mixed / collectibles turn into score**

- Looked at the records of POLAR NS, LURE AWAY, DRUNK TILT and SCAFFOLD NOW (all Flash). All have an interaction "moving hazards or walls in one direction over time" and `camera: mixed`.
- The name matches the records. But the meaning of `camera=mixed` is hard to convey on screen.

**h0.65-01 (81 works, unstable). Name: scores on collision / scoring in time order (timing=sequence) / the effect of scoring on collision**

- Fact: there are many split tokens. At h0.60 it splits into 7 groups (h0.60-02, 05, 07, 11, 12, 19, 29) and works in no group.
- Interpretation: a catch-all group gathered by "points come from collisions", a property common to many works. Showing a name would make it look like a genre.

### Rule volume × isolation (facts)

- **Rule volume**: the number of distinct confirmed tokens. Min 20, median 52, max 202.
- **Isolation**: excluding the same game, the average original distance to the 3 closest works (the same choice as Nearest). Min 0.218, first quartile 0.428, median 0.501, third quartile 0.567, max 0.747. Computable for all 523, with 0 nulls.

#### Correlations (Spearman, 523 variants)

| Pair | ρ |
| --- | --- |
| Rule volume ~ isolation | **0.079** |
| Number of record rows ~ isolation | −0.002 |
| Number of categories with features ~ isolation | 0.248 |
| Records with only the author's statements ~ isolation | 0.056 (median 0.540 / others 0.500) |
| Rule volume ~ isolation with the effect of rule volume removed | −0.044 |
| Year ~ isolation (for reference, 512) | −0.268 |

- Rule volume and isolation met the guideline |ρ|<0.3. Unlike the 0.64 of the original "average rarity", the 2 axes are nearly independent.
- The value with the effect of rule volume removed hardly changes. So alternatives (a) (making rule volume the size of points) and (b) (using the value with the effect removed) were judged unnecessary.
- Bias from thin records (number of rows, records with only the author's statements) is also small.
- The correlation with the number of categories with features is somewhat higher at 0.25. For example, works with transformations or resource conversions tend to be apart from the majority that lacks them.
- The correlation with year, measured for reference, was −0.27. The medians of isolation by production environment are as follows.

| Production environment | Count | Median isolation |
| --- | --- | --- |
| browser | 327 | 0.469 |
| flash | 113 | 0.552 |
| windows | 28 | 0.571 |

- Interpretation: the surveyed works include many small browser works, which resemble each other. So newer browser works come out with lower isolation. Isolation is "a value relative to the density of surveyed works", not a measure of the rarity of the rules alone. The axis's description needs to say this.

#### Works at both ends

- **Most isolated**:
  - Masashikun Hi! (0.747)
  - The Kibasen (PC-98, 0.745)
  - Catalyst Reaction (0.740)
  - Fangs Out (Java3D, 0.737)
  - Least Best Room (0.726)
  - Mazer Mayhem (XNA, 0.724)
  - REV GRAV (0.712)
  - VISITAN (0.711)
  - L.A.2 (0.708)
  - GearToyGear (0.707)
- **Least isolated**:
  - Noiz (Java / Palm, 0.218)
  - FLOATER (0.237)
  - JUJUMP (0.251)
  - TILTED (0.269)
  - LIGHT DARK (0.274)
  - WallAll (0.288)
  - Noiz (WonderSwan, 0.290)
  - The 3 versions of Noiz are ports given separate game_ids in the registry (the decision of trial 1). They are each other's closest partners.
- **Isolated works with few rules** (rule volume 35 or less, isolation 0.6 or more):
  - Masashikun Hi! (31)
  - Palm Adventure (20)
  - SOROBAN FREAKS (27)
  - SLICK SLACK (34)
  - Cartographer's Expedition (35)
  - MAZTIC (35)
  - PingPongDash (32)
  - COT OFF LINE AMEBA (32)
  - CALC +-*/ (34)

### Trial 3: points for the author to decide

1. **Cut heights and minimum size**: are the 3 levels 0.50 / 0.60 / 0.65 with 3 or more different games acceptable?
   - If shown by scale, a proposal is h0.65 in the distance and h0.50 when zoomed in.
   - Proposal: keep these 3 levels.
2. **Handling unstable groups**: at h0.60 only 13 of 42 groups are stable.
   - (a) Show names only for stable groups, with unstable groups as faint areas without names
   - (b) Show names for all groups, with certainty shown by shading
   - (c) Loosen the criterion of certainty (for example, judge by average overlap)
   - Proposal: (a), so that catch-all groups like the largest h0.65-01 get no names.
3. **How names are written**:
   - (i) Duplication of Input and Actions: whether to treat the 2 as one aspect when choosing names. Then the remaining 2 of the name get other aspects (scoring, termination, transformation and so on). Proposal: treat them as one aspect.
   - (ii) Score `timeout`: change only the display to "scores over time or distance (timeout)", or handle checking the vocabulary's definition separately as KB maintenance on the side of [the data plan](../../games/mechanics-data-plan.md)? The records were not changed. Proposal: rewrite the display, and make checking the vocabulary a BACKLOG candidate.
4. **Adopting rule volume × isolation**: the correlation met the guideline. Offer them as Axes choices in viewer version 2?
   - If offered, the axis descriptions state that:
     - isolation is a relative value among surveyed works, affected by the large number of browser works (correlation with year −0.27).
     - it is not Novelty.
   - Proposal: offer them. The default axes stay as they are (Signal variety × Automation).
5. **Definition of boundary works**: changed during the trial to comparing average distances (silhouette). Is this definition acceptable?

### Trial 3: reflecting the decisions

The author took all 5 items as proposed.

1. **Cut heights and minimum size**: stay 0.50 / 0.60 / 0.65 with 3 or more different games. The viewer shows the coarse level in the distance, and the middle and fine levels as it zooms in.
2. **Unstable groups**: no names, shown as faint grey areas. Their group cards can be opened, showing that they are unstable and the condition that broke them most.
3. **How names are written**:
   - (i) The generator now treats Input and Actions as one aspect (clusters `clusters-0.2`). The rest of the name gets scoring, termination, effects and so on. For example, h0.60-03 is "hold to move / the player changes the score / ends on collision". The division into groups and certainty do not change.
   - Remaining duplication: scoring's `score_trigger` and the effect `trigger_op=…|score` also state the same fact in different categories. For example in h0.65-01 and h0.65-05, 2 of the 3 name items are this pair. Outside the scope of this decision, so not changed.
   - (ii) The viewer display was changed. Score `timeout` is "Scores over time or distance (timeout)", and effect `timeout` is "A timer (timeout) causes …" (the whole token display was revised into short English sentences; "Wording" in DESIGN.md). Checking the vocabulary was added as a candidate under "Verification and coverage" in the [BACKLOG](../../../BACKLOG.md). The records were not changed.
4. **Rule volume × isolation**: Rule count and Isolation were added to `axes` in `layouts.json` and offered as choices in the viewer. The default stays as it is.
   - Adoption is tied to the correlation guideline. If |ρ| becomes 0.3 or more at generation, the generator removes them from the choices automatically (manifest `trial_axes.selectable`).
   - While the axes are in use, the Axes notes and details show cautions about rule volume and isolation.
5. **Boundary works**: stay as the comparison of average distances (negative silhouette).

6. **Removing commonplace elements from names** (an additional decision): tokens held by 30% or more of all games are not name candidates (clusters `clusters-0.3`, with `share_all` saved on each token). Group members, areas, colours and certainty do not change.
   - Groups whose names became shorter: h0.65-02 (44 works) became only "Point to move".
   - Examples where name elements decreased or were swapped: h0.60-03 changed from "Hold to move / The player scores / The run ends on collision (failure)" to "Hold to move / Collision has no direct effect".
   - Unsettled: elements that lean towards a group but are hard to understand, such as "Collision has no direct effect" (`trigger_op=collision|-`, contact with no direct effect) and "The game moves things", now appear in names.
   - Unsettled: the duplication of triggers of scoring (for example "Reaching a threshold causes scoring / Scores at a threshold") remains (h0.50-08, h0.60-28, h0.65-18, 25, 33).

7. **Not showing unstable groups** (an additional decision): the "grey areas without names" of 2. were dropped; unstable groups are neither shown nor selectable. They remain in `clusters.json`.
8. **Removing the retrying in jsgame256 from comparison** (an additional decision): on the author's statement "retrying is not a feature of the games; it is unavoidable because of the constraint of implementing in 256 characters or less", the 9 effects in inoutcar, lineart, snowdrop, boxpress and piyopoyon that reset the score and the frame counter `T` on collision were excluded from the Atlas tokens (feature `tokens-0.4`, `CONSTRAINT_EXCLUSIONS` of generator 0.4.0. The record JSON is unchanged, and the 18 excluded tokens remain in `constraint_exclusions` in the manifest). The end condition "the run ends in failure on collision" was kept.
   - Effect: the 3 similar works changed for 13 variants (the jsgame256 works and those with them as neighbours, such as SIDE TO SIDE, PILEUP and Suzuri). The group "Scores at a threshold / Point to move / The player changes a timer" (boxpress, lineart, piyopoyon, snowdrop and others) became unstable and is no longer shown.
   - Values after rebuilding: groups at the fine level 34 (27 stable), middle 42 (13), coarse 38 (15). The correlation of rule volume and isolation is ρ=0.070. Consistency with 2D (same group among the 5 nearest points) is 0.43 / 0.47 / 0.53. The figures in the text stay at tokens-0.3.
   - Unsettled: the records of boxpress and piyopoyon have no end conditions, and the result of collision is written only as the retrying effect. After the exclusion, the result of collision does not appear in tokens for these 2 works. Whether to rerecord collision as failure is a separate decision as KB maintenance.
9. **The wording and names of picking up items** (an additional decision): the records' vocabulary has no pick-up effect, so pick-ups are recorded as "the player removes (destroy) a collectible". `interaction=player|destroy|collectible` is held by 110 of 523 variants, with triggers collision 76, collection 31, proximity 11 and so on, almost all pick-ups of items. 95 of these works also have the resource conversion "A collectible turns into …", recording the same event from 2 sides.
   - The display was revised to "The player picks up a collectible".
   - When choosing names, the 2 are treated as one aspect (clusters `clusters-0.4`). h0.50-21 became "A collectible turns into score (used up) / Point to move / Speed increases over play". The division into groups does not change.
   - In distances, the same event is still counted as 2 tokens (the token definition was not changed).
   - Unsettled: the duplication of triggers of scoring ("Scores by collecting") alongside resource conversion ("turns into score") remains (for example h0.50-20).
10. **Token audit**: unsuitable and self-evident elements were audited across the whole. The decisions and how they were reflected (excluding `timing=sequence`, feature `tokens-0.5` and so on) are recorded in [the token audit](atlas-token-audits.md#atlas-token-audit-unsuitable-and-self-evident-elements).

Viewer version 2 was implemented next. Details are in [DESIGN.md](../../DESIGN.md#mechanics--axes-version-2-groups-and-reasons-for-similarity).

- Checks: the following were added to `tests/mechanics.cjs`. The existing 7 checks and `tests/atlas-build.py` also passed.
  - Switching levels of groups, and names only on stable groups
  - Group cards and direct links
  - Contribution bars
  - The count of lit points matching the count from `features.json`
  - Group colour
  - Ticks and notes of the new axes
  - The wording of `timeout`
- Performance (headless Chromium, 1440×1000):
  - p95 frame interval during continuous panning about 17ms (Star, Mechanics, Axes)
  - p95 from selection to showing details about 28–39ms

### Trial 3: files

- Groups and trial axes: [scripts/build-atlas-clusters.py](../../scripts/build-atlas-clusters.py) (clusters `clusters-0.1`, standard library)
- Upstream generators: [scripts/build-atlas.py](../../scripts/build-atlas.py) now also removes the old `clusters.json`. [scripts/build-atlas-layout.py](../../scripts/build-atlas-layout.py) removes `clusters.json` and the trial 3 items of the manifest when it rewrites layouts.
- Checks: the following fixed examples were added to [tests/atlas-build.py](../../tests/atlas-build.py).
  - Works with the same tokens form the same group.
  - Tokens held by all do not become names.
  - Groups of only the same game are not counted.
  - The isolation of works with the same features is 0.
  - null if there are fewer than 3 comparison partners.
  - Levels are nested.
- Checks: structural checks of the outputs (members not duplicated within a level, the total with works not in a group, the number of name tokens, parent-child containment, the values of the trial axes, hashes) were also added.
- Outputs:
  - `data/atlas/clusters.json` (new)
