---
title: "Plan for expanding the game mechanics data"
type: game
tags: [game, game-design, workflow]
sources: []
status: draft
---

# Plan for expanding the game mechanics data

A design proposal that brings together the survey prompt the author presented and its review. It is not a record of confirming the mechanics of existing games. The author's survey principles and 17 items are kept, and the references, unknown values and version control below are recorded as amendments proposed by the agent. At first, implementation, settling the vocabulary and individual surveys had not started. On the request to carry it out, [the initial pilot results](../notes/history/mechanics-pilot.md) and [the record foundation](mechanics/README.md) were implemented. The 0.1-draft proposal and the fictional example below are kept as the record at the time of the proposal.

## Purpose and division of roles with existing data

Extract inputs, actions, state changes, object relationships, resource conversions, scoring, progression and end conditions from primary sources, so that many games can be compared. Impressions, introductory articles and assessments of historical importance are not the purpose.

- [The game list CSV](../sources/abagames_games.csv): keeps the existing information of titles, categories, links, images and display order.
- [The chronology ledger](chronology.csv): keeps the release, revision and estimated years and their evidence. The mechanics survey does not overwrite years without permission.
- Mechanics JSON: records the structure of games and rules in separate files. Many columns are not added to the CSV.
- [The viewer extension plan](../notes/history/atlas-plan-and-trials.md#aba-games-atlas-viewer-extension-plan): the specification of display and exploration built from the data above. The survey data can also be used for future questions beyond this viewer.

`games/mechanics/<game_id>/<variant_id>.json` is the candidate location for the JSON. This was left pending at the proposal stage; on the request to carry it out, this location was adopted. Raw fetched sources and hand-checked structured data are kept apart, and the latter is not overwritten by bulk regeneration.

## Stage 1 priorities and completion criteria — revised

After the initial pilot, the author said that surveying all enemies and all stages is unnecessary "at least until a stage 1 survey has been done for all games", and instructed a revision to align that policy with the information needed for the first version of the Atlas. **After repairing the gaps in the records of the existing pilot, the stage 1 survey of all games takes priority. Covering all enemies, all stages and all bullet patterns is not a completion criterion of stage 1.**

The target population is the games in the current catalog and the games outside the catalog already known in the KB. The catalog's tools and collections are told apart from individual games, and known omissions are not removed from the targets. At the start of the survey the target list and its version are fixed, and games found later are added with a history. "All games" is the state reached for this explicit target set; it does not mean that unknown works are covered.

Stage 1 records the main mechanisms of operation, reward, danger and progression of each game by the same criteria. For each work, started, required items confirmed, required items with gaps, sources unobtainable and out of scope are told apart, and gaps and stop reasons are kept. Having gone through all targets once and all variants being placeable in the Atlas are counted separately. Do not keep digging into works that cannot be confirmed so long that work on other works stops.

### Survey priorities on resuming

On resuming the existing goal, the author instructed that collecting and confirming the common 15 slots and their evidence for all works takes priority, resolving unclassified main states, roles and relationships and gaps in the records. Detailed numbers, formulas and rare exceptions not needed for the initial comparison, and covering all enemies and all stages, are postponed. Existing detailed records are kept.

Additional confirmation is limited to the scope that resolves questions about required slots. Not having run a detailed exception is not made a new placement condition by itself; when a main classification or an important effect is missing, it is left as a gap. Missing sources are recorded as unknown, and having gone through all targets and completing confirmation of required items are counted separately. This does not delete existing detailed surveys or reinterpret them as confirmed.

### Survey scope common to all games

Fix the target version and mode, and take the following functions as the scope of the main rules.

- The functional inputs and actions of the player or the controlled object during play. Synonymous keys and differences of direction or amount of speed are not split. Functions the controlled object performs without input, such as automatic movement, automatic attacks and attached weapons, are included. All enemy AI actions, display, sound and menu operations do not count as actions.
- The functional types of objects those actions connect to; the main interactions such as reward, damage, defence, collection, spawning and attachment; their conditions, effects and important processing order. Not every process for each named special enemy is surveyed; the main functional types are used.
- States and resources that affect the controlled object's abilities, actions, rewards and dangers, and their conversions, role changes of the same instance, and ongoing object relationships.
- Space and time of the normal operating area, rule-relevant leftovers, main scoring and modifiers, stage progression and difficulty changes, and the termination of life / stage / run and the like, and losses that do not end them.

Modes with real rule differences are split into variants. Spawn tables of all stages, numbers and bullet patterns of all enemies, random distributions, rare exceptions and optimal overall strategy are left to later stages. When official descriptions and the like show that another stage has rules that change the main structure, only that difference is additionally checked, without widening to covering all stages. Additional surveys and running checks when the basic rules themselves are unknown are also limited to the scope that resolves the question.

### Stage 1 Atlas common check table

The initial comparison profile is `stage1-core-sets-v1`. All required slots below are limited to the common scope above. For each slot, the adopted record IDs / JSON Pointers, the confirmed scope, the claim IDs and the confirmation state are kept in the check table and handed over to the Atlas feature manifest. Required slots are not re-chosen per work to be only the items that could be confirmed.

| Category | Required slots confirmed in stage 1 | Details not included in the initial distance |
| --- | --- | --- |
| Input | List of functional mappings during play, the referenced signal.category, temporal_mode and action.category. If there is no input, its basis. | Listing all synonymous keys, differences of physical devices, menu operations. |
| Actions | List of functional actions in scope, category, continuous, automatic, important conditions and direct effects. | All enemy AI behaviour, exact matches of amounts and coordinates. |
| Interactions | Roles or state.category of actor/target of the main interactions, trigger.category, effect.operation and its target, direction of ongoing relationships. | Exceptions of all enemies and bullet patterns, judging semantic equivalence of condition expressions. |
| Role transitions | remove_roles→add_roles of the same instance of the main objects, kept apart from spawning another instance. If absent, the scope and basis. | Lists of transformations of all enemy types. |
| Resource conversion | Main state.category related to abilities, rewards and dangers, input/output category or roles of confirmed conversions and whether consumed. The absence of conversions is also recorded with a basis. | All internal variables, covering initial values and bounds, amounts, covering reversibility. |
| Space/Time | gameplay_dimensions, boundaries and what they apply to, connectivity, scrolling, camera, kind/scope of main leftovers, time progression and input dependency, main time manipulation category/usage and timing category. | Layouts of all stages, real seconds and cooldown amounts, leftovers that are only visual effects. |
| Scoring | Main scoring trigger.category→score, main modifier.category. If there is no scoring, not applicable with a basis. | score_survival_relation, points of all enemies, overall strategy. |
| Progression | Main structure, advancement.category, difficulty.direction / target category, main termination.scope/outcome/category, and losses that do not end. | Order of all stages and spawn tables, all boss / timeout exceptions, detailed difficulty formulas. |

Required slots are judged by whether they are confirmed. When a set exists, the functional types within the common scope are listed, and one confirmed example is not treated as the whole. If the classification of a main state is pending, the slot counts as having a gap, and the confirmed parts alone do not make a complete profile. Values outside the scope recorded for detail are not added to distances or Axes automatically.

Important effects are not left only in prose but connected to effects, states and typed references. For example, if movement is confirmed but move.effects is empty, the gap in the record is repaired. "Not surveyed because outside stage 1's scope" and "confirmed absent within the scope" are told apart, and only the latter uses a known empty set.

Stage 1 required items confirmed is the state where every slot of the check table has a confirmation with evidence or a judgement of not applicable, and the reference checks and the second read against the original sources are done. It does not mean draft→done of a KB page or that the survey of all rules is complete. The initial Atlas distance adopts only explicit claims, so variants that still have inferred, unknown or unclassified items after going through the survey scope can be left unplaced.

### Stopping, cost and digging deeper

Before moving to the next work, record the sources examined, the remaining gaps, what further survey would resolve them, and the stop reason. Record the time of fetching, first reading, structuring, the second read and any needed running checks separately, without mixing in the time of building the foundation. The earlier pilot has no per-step time measurement, so it is not reused as a measured cost for all works.

Until stage 1 has gone through all targets, the queue does not assume surveys covering all enemies and stages. Even after that, uniform deep digging is not required; works and areas are surveyed when a concrete comparison or study needs them. Additional confirmation of main rules missing in stage 1 is treated as separate work from covering surveys.

## Survey targets and identification

Each survey fixes the title, known URLs and repositories, platform, version, mode/ruleset and target commit.

`game_id` is the permanent identifier of a work, `variant_id` the identifier of a version and rules, and `catalog_work_ids` the mapping to the existing catalog. Identifiers derived from existing titles and URLs are not taken as is as permanent work IDs. The identity of multiple publication destinations and ports is decided on confirmed evidence, and left pending when unknown.

A mode or version that changes the meaning of input, collision results, scoring, object relationships, resource conversions, end conditions, abilities or the structure of risk is a separate variant. At first a complete record per variant is used, without introducing complex inheritance or difference formats. Evidence for shared content can be shared.

## Survey procedure

1. Search across the catalog, individual pages, related principles, libraries and writing. Do not copy an existing page's `draft` as confirmed fact.
2. Check the code, official READMEs, manuals and distribution pages, play, the author's commentary and secondary sources. Code takes priority, but unused processing, version differences and mismatches between implementation and description are kept.
3. Keep the commit and file location for repositories, the version and hash for distributions, the URL and fetch date for pages, and the version used, procedure and observation record for play.
4. Structure the confirmed rules, and connect every important statement to evidence. Do not settle anything on secondary sources alone, and do not fill in unknowns.
5. Map to the normalised vocabulary. Proper names are kept in `original_name` and the like, but are not mixed into the classifications used for comparison.
6. Check the references and evidence, and do a second read against the original sources. State what was not surveyed, what disagreed, and what was set aside for cost.
7. Apart from the JSON, summarise in 100–200 characters only the characteristic causal structure, the features useful for comparison and the remaining uncertainty.

Fetching prefers existing local sources and caches. External fetching is limited to the sources needed, and cached to avoid re-fetching. The survey scope and stop reason are recorded, and fetching everything for all works is not a condition of the initial stage.

## The 17 items recorded

| Item | What is recorded, and points to watch |
| --- | --- |
| game | Title, author, platform, implementation, work ID, variant. The year separates the ledger reference from a display value with evidence. |
| input | Physical devices, signals, input→action, temporal meaning. Mappings also carry the IDs of the input source. |
| actions | Action ID, generic category, continuity, automation, conditions. Automatic actions and actions the player performs directly are told apart. |
| entities | Entity ID, original name, functional roles. Roles are recorded, not appearance. |
| role_transitions | Adding and removing roles of the same object. Kept apart from spawning another object after destruction. |
| interactions | Actor, target, trigger, effects, exceptions. Relationships such as attachment, ownership and containment can be recorded alongside. |
| state_variables | Type, unit, scope, initial value, bounds, function. Unknown numbers are not filled in. |
| conversions | Inputs and outputs, amounts, whether consumed, conditions, reversibility. Mere simultaneous changes and prerequisites are not taken as conversions. |
| causal_relations | In principle increases / decreases / enables / disables / converts_to / triggers / requires / risks. Source and target are referenced by ID. |
| space | Separates in-game dimensions, rendering, boundaries and connections, scrolling, camera, and leftovers with their duration. |
| time | Time progression, input dependency, time changes that can be operated, timing conditions. realtime and input_driven are not made exclusive. |
| progression | Stage structure, advancement conditions, difficulty changes. Kept apart from scoring and termination. |
| termination | Scope such as life / round / stage / run, success or failure, conditions, penalties that do not end. |
| scoring | Scoring events, modifier conditions, formulas and amounts, relation to survival. Local conflicts in the rules are kept apart from demonstrated strategic trade-offs. |
| hardware_affordances | Only when the rules make use of hardware-specific properties. Merely supported machines are not entered. |
| derived_patterns | Interpretations derived from the structures above, basis, reasons for the inference. Kept apart from primary observations. |
| evidence | Connects each claim to its source, location and confirmation state. Uses the connection rules below. |

## Proposed specification of evidence and unknown values

Rules, interactions, conversions, causal relations and the like get local IDs and are connected to claims by `evidence_ids`. A claim has a JSON Pointer to its target. Sources are gathered in a separate `sources`, so that one claim can refer to several sources.

The claim states are `explicit` / `inferred` / `uncertain`. `inferred` requires a reason for the inference. It can be used for every item, not only derived_patterns. Contradictions between sources are recorded without deleting either side.

When a value is not obtained, it is `null` according to its type. The string `unknown` is not put into numbers or booleans. The survey state of an item is held separately as `confirmed` / `unknown` / `not_investigated` / `not_applicable` / `partial`. An empty array or false alone does not represent not surveyed. "Confirmed absent" combines `confirmed` with an empty array or the like.

A confidence value of 0–1 is optional in the first version, as its criteria are undecided. Source type, confirmation state and reasons for inference take priority, and uncalibrated numbers are not treated as probabilities.

For concrete examples of connecting evidence, section structure and references, see "A complete record of a fictional game" at the end. At the time of the proposal, the JSON Schema and machine validator were not implemented. For the implemented version 0.1, see [the record guide](mechanics/README.md).

## Field types and initial value lists (0.1-draft)

The following is the initial specification proposed for the survey. Both fixed enumerations and vocabularies raise the version when changed. "Fixed" means the surveyor does not add values on the spot. "Extensible vocabulary" means existing values are preferred, and a candidate can be proposed when nothing fits.

### Common rules

- The 17 sections always exist. Each section's `coverage` is `confirmed` / `unknown` / `not_investigated` / `not_applicable` / `partial` (fixed). `partial` means only part is confirmed, with the unsurveyed scope written in `gaps`.
- The simple array sections are `actions` / `entities` / `role_transitions` / `state_variables` / `conversions` / `causal_relations` / `hardware_affordances` / `derived_patterns` / `evidence`. Their form is `{ "coverage": "...", "items": [], "gaps": [], "evidence_ids": [] }`.
- The compound sections are `game` / `input` / `interactions` / `space` / `time` / `progression` / `termination` / `scoring`. Their form is `{ "coverage": "...", "data": {}, "gaps": [], "evidence_ids": [] }`. The fields below go inside this data. interactions.data has `items` and `object_relationships`, and input.data has `devices` / `signals` / `mappings`.
- coverage is the state of the whole target. The states of mixed parts map relative JSON Pointers within data/items to states in `field_coverage`, for example `{"/modifiers": "confirmed", "/score_survival_relation": "unknown"}`. The evidence for partial values is mapped by claim.targets.
- `confirmed` is the state where the scope to be recorded was confirmed; it does not mean that every claim is `explicit`. An empty array expressing absence records its survey scope and evidence.
- Each record's `id` is a string unique within the variant. References are `entity:<id>` / `action:<id>` / `state:<id>` / `interaction:<id>` / `conversion:<id>` / `relation:<id>` / `event:<id>` / `rule:<id>` / `device:<id>` / `signal:<id>` / `mapping:<id>` / `role_transition:<id>` / `object_relationship:<id>` / `modifier:<id>` / `pattern:<id>` / `control:<id>` / `random_process:<id>`, and refer only to targets that actually exist.
- References resolve as follows: entity→entities.items, action→actions.items, state→state_variables.items, interaction→interactions.data.items, conversion→conversions.items, relation→causal_relations.items, event→scoring.data.events. rule→the ids of progression.data.advancement_conditions / difficulty_changes and termination.data.conditions. device/signal/mapping→the corresponding arrays of input.data, role_transition→role_transitions.items, object_relationship→interactions.data.object_relationships, modifier→scoring.data.modifiers, pattern→derived_patterns.items, control→game.data.control.controllers, random_process→progression.data.random_processes. Rule IDs are not duplicated across the several arrays either.
- A detailed description and a summary of the same phenomenon are linked by `describes` (an array of typed references). Even in separate records, they are not added as independent features unless they differ meaningfully. The existence of references and the consistency of reference types are checked.
- `evidence_ids` is an array of claim ID strings, required for important statements. Metadata is also linked to claims by JSON Pointer. Values for comparison other than proper names and notes are not left as free text only.
- An unknown scalar is `null`, and an unknown whole set is also `null`. `[]` is a known empty set. A partially known set uses the known elements with `partial` and gaps. false is used only for a confirmed negative.
- Free-text `notes`, `gaps`, condition descriptions and reasons for inference are strings or arrays of strings. Not surveyed, unobtainable and set aside for cost are told apart.
- An item that does not fit the extensible vocabulary has a `null` classification value, with `classification_status: "pending"`, `proposed_value` and a reason kept. When classified, `classification_status: "assigned"`. unknown and unadopted terms are not confused.
- At the top level there are `schema_version`, `vocabulary_version`, `game_id`, `variant_id` (required strings), `catalog_work_ids` (an array of strings), `surveyed_at` (an ISO date), the target scope `survey_scope` (the object below), `sources` and `record_kind` (fixed values `researched` / `synthetic_example`).

### 1. game

`title` is a required string, `author` a string or null. `platforms` and `implementation` are arrays of strings or null. platform holds existing machine and OS names, and implementation language and engine/library names; they are metadata, not mechanics classifications.

`version`, `mode` and `ruleset` are strings or null. Even if the target version is unknown, `variant_id` and the survey scope are required. An unknown version is not merged with a settled one. `variants` is an array of references to variant IDs belonging to the same game; rules of other variants are not mixed into this field.

`chronology_refs` is an array of references that identify ledger records (work ID, and matching keys such as source and date). Ledger row numbers alone are not used as permanent references. The display `year` is an integer or null, and for a range `year_start` / `year_end`. `date_basis` is `release` / `revision` / `provisional` (fixed) or null. The ledger's notes on estimates and their evidence are carried over.

By the author's decision, vocabulary 0.6 added `mechanic_tags`, the mechanisms a game has as a whole. It is an array of `{tag, basis, notes, evidence_ids}`, and the tag is one of the author's 2023 mechanic tags ([copy](../sources/mechanic-tags-2023.md)): the 54 tags for player, weapon, obstacle and rule, and the 16 tags of field for space and shape (70 in all). Their meaning follows the tag's description. basis is `author_index_2023` if the author gave the tag to the work (the claim is explicit, citing the copy), and `survey` if the surveyor judged it from the original sources (the claim is inferred). The 3 tags of field for subject matter (space, water, weather) are outside the scope of comparing rules and are not included (the author's decision). The field tags for space and shape are given separately even when they overlap with the `space` section (`gameplay_dimensions` and the like): the `space` section is the record's reading, the tags are the author's classification. Even for works with the author's tags, the surveyor may add tags the author did not give (basis=survey). When the author's tags disagree with the record's reading, values follow the record's reading (the author's decision; the 12 cases of [the audit of omissions](../notes/history/atlas-token-audits.md#atlas-token-audit-omitted-characteristic-elements)). The author's per-game tags are copied without deletion, and the disagreement is written in the claim's reasoning.

### 2. input

`devices` is an array of `{id, category, original_name}`. The initial category vocabulary is `button` / `dpad` / `keyboard` / `mouse` / `stylus` / `joystick` / `analog_stick` / `touchscreen`. button and dpad are input parts, keyboard and the like are devices; `part_of` with a typed device reference can express the composition. Both are not counted as independent inputs.

`signals` is an array of `{id, device_id, category}`. The initial category vocabulary is `press` / `release` / `hold` / `discrete_direction` / `absolute_position` / `relative_motion` / `analog_value` / `path` / `gesture` / `tap_frequency`. Aggregate signals such as path and frequency can name the original signal with a typed reference in `derived_from`.

By the author's decision, vocabulary 0.6 added an optional `key_range` to signals. Its only value is `whole_keyboard`, given to signals where the choice of which key to press is itself the content of the operation (the key layout corresponds to positions on screen, or typing letter or number keys). It is not given to arrow keys or a fixed handful of buttons. category stays press if it is the moment of pressing. Whether it is position or letters is written in the signal's notes. The evidence is a claim (explicit) citing the location in the original sources that describes how the keys are used.

`mappings` is `{id, signal_ids, action_ids, temporal_mode, conditions, notes, evidence_ids}`. device_id, signal_ids and action_ids are typed references (the latter two arrays), and a single input causing several actions is kept too. The initial temporal_mode vocabulary is `instantaneous` / `continuous` / `duration_sensitive` / `release_triggered` / `timing_sensitive` / `sequence_sensitive`. If several apply it is an array; if they apply under different conditions, the mapping is split.

### 3. actions

Has `id`, `category`, `continuous`, `automatic`, `conditions`, `effects`, `notes` and `evidence_ids`. effects has the same form as in interactions and records direct results such as the amount moved. The initial category vocabulary is `move` / `aim` / `attack` / `defend` / `evade` / `capture` / `release` / `transform` / `place` / `manipulate` / `select` / `accelerate` / `rotate` / `attach` / `detach`.

The boundary between `transform` and `manipulate` (the author's decision): `transform` is an operation that changes the size, length, shape, colour or phase (solid / passing through, form) of the body of the ship or an object (including attached arms, tongues, strings and lines); `manipulate` is an operation that changes other states (path, gravity, cells of the field, speed, time, viewpoint, multiplier, progression). The reach of an effect (selection range, interference range, detection ring, beam range, counterattack arc) is not a body, so it is `manipulate`. An operation where the change of shape is only a by-product of another function (charging, slowing, pushing in) stays `manipulate`, following the main function shown by purpose. With this boundary the classification of 22 actions was corrected (all inferred, with the reasons in the claims' reasoning).

continuous and automatic are booleans or null. automatic does not mean executed every frame; it means the action fires without direct input. When it changes by condition, records are made per condition.

By the author's decision, vocabulary 0.6 added the action's purpose, `purpose` (an optional array). category expresses the kind of movement (move, accelerate, manipulate), while purpose expresses what the operation is for (extend, thrust, stop). The values are the 31 verbs of the action tags in the author's 2023 mechanic tags ([copy](../sources/mechanic-tags-2023.md)), with meanings following the tags' descriptions: `adjust_angle` / `attack` / `avoid` / `change_field` / `charge` / `defend` / `defenseless` / `detach` / `erase` / `extend` / `fall` / `flap` / `go_forward` / `inhale` / `jump` / `jump_into_another` / `locate` / `move` / `pierce` / `power_up` / `reverse_state` / `rotate` / `select` / `select_route` / `shoot` / `spawn` / `split` / `stop` / `throw` / `thrust` / `turn`.
- Given to actions caused by player input (automatic=false). If an action that returns automatically when input stops (an extended thing shrinking, a raised thing falling) is recorded as a separate action, it gets the same purpose. If the return is merged into the same action as other processing such as automatic movement, that action does not get it (as it would misrepresent that action's purpose). Automatic actions unrelated to input (automatic advance, automatic firing) do not get it.
- When the author gave action tags to the work, the tag's verb is given to the corresponding action, the claim's status is explicit, and the copy is the source. The judgement of which action it corresponds to is written in reasoning. For works and actions without the author's tags, the surveyor judges from the original sources, with status inferred.
- Of the author's tags (`on got item:`), those that happen on picking up an item (power up, spawn, reverse state) are given to the `purpose` of the pick-up interaction (interactions).
- Actions that fit none of the 31 verbs get none, with a note in notes. Adding values is the author's decision.

### 4. entities

`id`, `original_name` (a string or null), `roles` (an array of classification terms or null), `notes`, `evidence_ids`. The initial roles vocabulary is `player` / `enemy` / `projectile` / `obstacle` / `collectible` / `weapon` / `terrain` / `attachment` / `hazard` / `resource` / `target`.

An entity represents a functional type. roles are the roles that type can have, not necessarily all active at once. Conditional changes are recorded in role_transitions.

### 5. role_transitions

`id`, `entity` (an entity reference), `remove_roles`, `add_roles` (arrays of the roles vocabulary), `trigger`, `conditions`, `evidence_ids`. Expressed as adding and removing roles, not a single from/to.

trigger is the trigger object described below. If it is unknown whether the change is of the same instance, the claim is uncertain, and spawning another instance after destruction is not settled as a transformation of the same individual.

### 6. interactions and object relationships

`id`, `actor`, `target` (entity references or null), `trigger`, `conditions`, `effects`, `notes`, `evidence_ids`.

trigger is `{category, refs, description}`. The initial category vocabulary is `collision` / `proximity` / `alignment` / `attack` / `timeout` / `input` / `destruction` / `collection` / `state_threshold`. Vocabulary 0.4 added `periodic` (the author's decision). periodic is for repeatedly adding points, resetting or deducting according to an ongoing state (survival, distance, speed, size, riding, holding and so on), triggered by the arrival of an update itself (or a fixed number of updates or a fixed amount of scrolling) (for example survival points every frame, points proportional to the amount of scrolling, size points every 30 ticks). timeout is used for running out of time, expiry of a time limit, settlement, and world-side events caused by the clock (pitching at fixed intervals, delayed explosions, the end of effects and so on). Points added every frame because of proximity, contact or input (grazing points and the like) keep the classification of their cause (proximity and so on). periodic is used for triggers of scoring. Ongoing processing done every update other than scoring (moving things by scrolling, raising difficulty every update and so on) is treated as having no trigger, with trigger.category null. timeout is limited to running out of time and deadlines (the author's decision). refs is an array of references to entities, actions, states, events and so on. Where actor does not apply, such as world-wide events, it is null with the reason stated. For world-side processing caused by the clock or progression (trigger.category timeout, periodic or state_threshold, or null for ongoing processing with no trigger), the trigger's classification is enough as the reason for a null actor, and per-row notes are not needed. If the effect acts on a single entity only, target is that entity (the author's decision). When it is null with triggers such as input, contact or destruction, the reason is still written in notes.

conditions is an array of `{refs, expression, description}`. expression is a string of the confirmed formula or null, not code to execute. If scope, exceptions or processing order matter, they are kept in description. If the conditions have not been confirmed, the array is null.

effects is an array of `{operation, target, value, expression, notes}`. The initial operation vocabulary is `destroy` / `damage` / `move` / `spawn` / `transform` / `attach` / `detach` / `reflect` / `absorb` / `modify_state` / `score` / `consume_resource`. target is a typed reference. value is a confirmed number, string or boolean or null, and expression a confirmed formula or null. The meaning and unit for the operation are recorded in notes.

`object_relationships` in the same section is an array of `{id, subject, relation, object, conditions, evidence_ids}`. subject/object are entity references. The initial relation vocabulary is `attached_to` / `owned_by` / `contains` / `targets`. Ongoing relationships are kept apart from the interactions that start them.

### 7. state_variables

`id`, `original_name`, `category`, `scope`, `owner`, `value_type`, `unit`, `initial`, `bounded`, `minimum`, `maximum`, `functions`, `evidence_ids`.

The initial category vocabulary is `health` / `time` / `energy` / `score` / `multiplier` / `charge` / `inventory` / `body_size` / `speed` / `visibility` / `difficulty` / `position`. The fixed scope values are `entity` / `world` / `session`. The original proposal's player/enemy is expressed not by scope but by an entity reference in owner and roles.

A revision during the survey added `orientation` / `mode` / `level` / `configuration` in vocabulary 0.2. schema_version stays 0.1. Angles and firing directions are orientation, functional states that switch abilities or processing branches are mode, progression steps such as world/step are level, and matched content such as colours, attributes and ordered arrangements is configuration. Held items counted or consumed stay inventory, time stays time, difficulty coefficients stay difficulty, and level numbers are not unconditionally taken as difficulty. Role changes are not made from changes of posture alone.

By the author's decision, vocabulary 0.5 added `distance` to the state classes. It is used for remaining distances that decrease with the amount of scrolling or movement and cause spawning, unlocking and the like when they go below 0 (until the next spawn, until turning is possible, until detonation is possible, and so on; including the same form counting up to a threshold), and the direction of a difficulty change is the direction of that length. Waits counted in time are time, and distances, lengths and ranges between things remain position, body_size, configuration and so on as before.

By the author's decision, vocabulary 0.3 was added. These additions are for classifications held pending because they did not fit the existing vocabulary: the roles `source` (produces things or resources, or supplies them nearby) / `force_field` (exerts force within a range) / `shield` (blocks attacks on others) / `breaker` (breaks walls and terrain); the relations `linked_to` (joined by reference, distance, spring and so on, so processing of one reaches the other) / `follows` (traces the past positions or path of another thing); the state classes `force` (an applied force) / `load` (a load or heat that builds up and restricts actions at its limit); the score modifier `visibility`; and the value_type `sequence` (an ordered sequence). The definitions are kept in the changes of [the vocabulary](mechanics/vocabulary.json). The added values can be used only in records declaring 0.3, and the check confirms the version.

The mapping of the old classes is identity, the 4 new classes are additions, and old pending items are not replaced in bulk. [The vocabulary](mechanics/vocabulary.json) keeps the state list per version and the mapping table, and the check rejects classes not usable in the version a record declares. Only records whose mapping was confirmed in the original sources are migrated to vocabulary 0.2, updating the claims, adopted Pointers and review hashes. This is not a revision that reduced the 15 required slots of the initial profile.

The fixed value_type values are `integer` / `number` / `boolean` / `enum` / `set` / `vector` (vocabulary 0.3 added `sequence`). sequence is a sequence whose order is meaningful; domain.element_type holds the type of its elements (`integer` / `number` / `boolean` / `enum` / `vector`, with components for vector), and initial is an array. It is kept apart from set, which has no order. `domain` is `{allowed_values, element_type, components}`. enum has an array of JSON scalars in allowed_values; set has element_type (the same value_type vocabulary; nested set/vector are out of the initial scope) and allowed_values if needed; vector has an array of `{name, value_type, unit, minimum, maximum}` in components. Attributes that do not apply are omitted. An initial enum value is within allowed_values, a set is an array without duplicates, a vector is an object keyed by component name, and unknown components are null. unit is a string or null, initial a JSON value matching the type or null. bounded is a boolean or null. minimum/maximum are numbers or null, kept even when only one bound is known. Ranges of non-numeric types are expressed separately by allowed values.

functions is an array of `{refs, description}`, referring to where the state is used. Its use is not guessed from the mere existence of the state.

### 8. conversions

`id`, `inputs`, `outputs`, `trigger`, `conditions`, `reversible`, `evidence_ids`. inputs/outputs are arrays of `{ref, quantity, expression, consumed}`. ref is a state/entity reference, quantity a number or null, expression a formula or null. consumed is a boolean or null on the input side only. outputs record what is produced or increased.

reversible is a boolean or null. If a reverse conversion is confirmed, it is referenced by `reverse_conversion_id`. Resources that are only prerequisites are not confused with conversions involving consumption; they are recorded in conditions or causal_relations.

### 9. causal_relations

`id`, `source`, `relation`, `target`, `conditions`, `evidence_ids`. source/target are typed references. The initial relation vocabulary is `increases` / `decreases` / `enables` / `disables` / `converts_to` / `triggers` / `requires` / `risks`.

The direction is from source to target. `A requires B` has A as source and B as target, and is not confused with enables from B to A. `risks` records conditions under which the source can cause a disadvantage to the target, not a researcher's impression that something looks dangerous. When the same phenomenon is also recorded as a conversion or the like, `describes` refers to the original record, so it is not double-counted as independent evidence or a feature.

### 10. space

- `gameplay_dimensions`: fixed values `0d` / `1d` / `2d` / `3d` or null. 0d is when positional relationships play no part in the rules.
- `rendering`: extensible vocabulary `text` / `2d` / `pseudo3d` / `3d`. Kept apart from in-game degrees of freedom.
- `boundaries`: an array of the extensible vocabulary `bounded` / `unbounded` / `wrap`, annotated with the axis or area it applies to.
- `connectivity`: an array of the extensible vocabulary `linear` / `circular` / `grid` / `network` / `continuous`. Several may apply.
- `scrolling`: extensible vocabulary `none` / `player_driven` / `forced` / `mixed`.
- `camera`: extensible vocabulary `fixed` / `player_follow` / `forced_scroll` / `player_controlled` / `mixed`. Scrolling conditions are recorded too.
- `persistence`: an array of `{entity_refs, kind, scope, duration, reset_conditions, evidence_ids}`. The initial kind vocabulary is `movement_trace` / `placed_object` / `destruction_trace` / `terrain_change`, and the fixed scope values are `instant` / `round` / `stage` / `run` / `between_runs`. duration is a confirmed time and unit or null.

Each value is null if unknown; not applicable is expressed by the survey state and a reason. For example, gameplay_dimensions is not made 3d from 3D rendering alone.

### 11. time

The fixed `progression` values are `realtime` / `turn_based` / `hybrid`, null if unknown. `input_dependency` is the extensible vocabulary `independent` / `action_advances` / `input_modulates` / `mixed`. Time progression and its relation to input are separate axes.

`manipulation` is an array of `{category, initiator, conditions, scope, evidence_ids}`. The initial category vocabulary is `pause` / `slow` / `accelerate` / `reverse`. The fixed initiator values are `player` / `system`. A mere pause menu and time manipulation in the rules are told apart by `usage: menu / mechanic` (fixed) and notes.

`timing_dependencies` is an array of `{category, refs, window, description, evidence_ids}`. The initial category vocabulary is `duration` / `release_timing` / `reaction_window` / `synchronization` / `sequence` / `frequency`. window is a confirmed time and unit or null. `duration` is used where a length of time matters to the rules (time limits and deadlines, rewards that decrease with time, the length of charging or holding, the duration of invincibility or effects, acceptance windows and so on); descriptions of processing order within one update go in sequence, and cycles such as waits for firing or spawning in frequency (the author's decision). `sequence` represents the implementation's processing order (for example updating stage→field→ship→shot in that order within one update, contact checks before movement, and so on) (the author's decision). Rules that ask the player for an order of inputs or actions do not go here; they are recorded in the input mapping's `temporal_mode: sequence_sensitive` or in the conditions of actions, interactions and progression.

### 12. progression

`structure` is an array of the extensible vocabulary `endless` / `stages` / `levels` / `waves` / `boss_cycles` / `single_objective` / `single_run`. single_run is a finite run with no stage structure, and does not imply a success goal. For example, endless and waves can coexist.

`advancement_conditions` is an array of `{id, category, refs, conditions, scope, evidence_ids}`. The initial category vocabulary is `score` / `survival_time` / `destruction` / `collection` / `distance` / `objective_completion`. scope records the name of the target stage.

`difficulty_changes` is an array of `{id, target, direction, trigger, expression, description, evidence_ids}`. target is a state or rule reference, and the fixed direction values are `increase` / `decrease` / `cycle` / `adaptive`. If what changes cannot be confirmed, do not settle it as merely "gets harder". direction is the direction of the value target points to (not the direction of difficulty). For targets of class time (waiting times, spawn intervals, effect durations, time limits), it is the direction of the length of time they represent. Remaining time that is reduced faster, or a counter that reaches its threshold faster, makes waits shorter, so decrease. When elapsed time itself is used as the source of difficulty, the target is not the elapsed time but the value that changes with it (interval, count, speed) (the author's decision). When a movement amount multiplied by difficulty is added to a position (class position), what changes is not the position value but the movement per update, so a computed state of class speed representing that movement (`<thing>-move-rate`, which need not be held as a variable) is added and made the target, with the direction of that amount. Existing speed states whose values difficulty does not change are not made targets (the author's decision).

### 13. termination

`conditions` is an array of `{id, scope, outcome, category, conditions, effects, evidence_ids}`. The fixed scope values are `life` / `round` / `stage` / `run`, the fixed outcome values `success` / `failure` / `neutral`. The initial category vocabulary is `resource_depleted` / `collision` / `timeout` / `objective_failure` / `objective_completion` / `stage_clear` / `player_exit`.

Scopes for which no conditional ending is confirmed are listed in `no_termination_scopes` with evidence. `none` is not mixed into conditions as if it were an event. `penalties_without_termination` is an array referring to interactions/effects, stating what is lost and which scope continues. The end of a life and the end of a run are not averaged as the same collision.

### 14. scoring

`events` is an array of `{id, trigger, conditions, effects, evidence_ids}`. The state that scores is identified by effect.target, and the value or formula is kept.

`modifiers` is an array of `{id, category, refs, conditions, expression, evidence_ids}`. The initial category vocabulary is `proximity` / `speed` / `chain` / `multiplier` / `risk` / `timing` / `accuracy`.

`score_survival_relation` is `{category, scope, basis, explanation, evidence_ids}`. The initial category vocabulary is `aligned` / `tradeoff` / `independent` / `conditional`. The fixed basis values are `rule_analysis` / `observed_play` / `strategy_validation`. If unknown, category is null. Overall survival rates or optimal strategies are not settled from local conflicts in the rules. If there is no scoring, that scope is not_applicable.

### 15. hardware_affordances

`id`, `feature`, `exploited_as`, `refs`, `importance`, `evidence_ids`. The initial feature vocabulary is `touchscreen` / `physical_key_layout` / `dual_dpad` / `screen_orientation` / `analog_input`. exploited_as holds a description of the function and references. The fixed importance values are `required` / `supports` / `incidental` or null.

required is when the target rule does not hold without that property, supports when it supports the rule but can be replaced by other input. Merely supported machines and decorative use are not entered as mechanics features. If irreplaceability is unconfirmed, do not assert required.

### 16. derived_patterns

`id`, `pattern`, `basis` (an array of typed references to the original rules and so on), `reasoning`, `evidence_ids`, and an optional `confidence`.

The initial pattern vocabulary is `object_role_transformation` / `risk_reward_coupling` / `action_creates_future_hazard` / `input_effect_multiplexing` / `resource_conversion_loop` / `hardware_affordance_exploitation` / `player_induced_difficulty` / `automatic_action_via_spatial_relation`.

Claims as interpretations are `inferred`, kept apart from the basis confirmed explicitly from primary sources. Matching pattern names alone does not make the causal structures the same. confidence is 0–1 or null, omitted if uncalibrated.

### 17. evidence and sources

`evidence.items` is `{id, claim, targets, status, references, reasoning, conflicts_with, confidence}`.

- claim: a required string stating the important statement.
- targets: a required array of JSON Pointers that exist in the record.
- status: fixed values `explicit` / `inferred` / `uncertain`.
- references: an array of `{source_id, location, observation_kind}`. An uncertain claim with no obtainable evidence may have an empty array, with the reason recorded in gaps. explicit/inferred require evidence.
- observation_kind: fixed values `implemented` / `documented` / `observed` / `reported`. Tells apart code, official descriptions, play and statements in sources.
- reasoning: a string or null. Required for inferred.
- conflicts_with: an array of claim IDs that disagree. Contradicting sources are not deleted.
- confidence: an optional number 0–1 or null. Not a substitute for the evidence state.

`sources` is an array of `{id, type, url, local_path, revision, artifact_hash, retrieved_at, version, protocol}`. The fixed type values are `source_code` / `official_manual` / `official_page` / `gameplay` / `author_commentary` / `secondary_source`. Attributes that do not apply may be omitted; unknown ones are null.

For code, revision is the commit and location the file, function and line range. For pages, the URL, fetch date and headings. For distributions, the version, hash and internal path. For play, the version, a protocol describing the operations and conditions, and references to video or observation records with times. At least one of url or local_path makes it referable.

## Record granularity and the boundaries of terms

### Splitting criteria

Actions are split by "a function performed by the player or the controlled object". If moving left and moving right differ only in a direction parameter, they are the same move, with the direction kept in the mapping. If the same button causes movement and attack at once, it connects to separate actions. Actions are not multiplied for different speed values alone. If automatic and direct-input triggering differ, they are separate actions.

Interactions are merged if the functional types of actor/target, the trigger and the result are the same. When the result differs while invincible and normally, or reflection happens only in a particular state, they are separate records by condition. Mere different call sites of the same processing are not split.

An entity is the type of a group of instances with the same functions, state transitions and interactions. Enemies differing only in colour or name are not automatically made separate entities. Different collisions or roles make separate types. Counts of individuals or one-to-one relationships are not inferred from type references. Relationships and effects can have a `binding` describing how target individuals are chosen.

Variants are split by real rule differences; mere adjustments of score amounts or speeds are in principle kept as version information of the same ruleset. But if the formation or ending of abilities, or the causal structure of strategy, changes, they are split. Differences of mode names alone do not split. The reason for the decision is kept in `variant_split_reason`.

### Classifications easily confused

| Term | Boundary |
| --- | --- |
| capture / collection | capture is an action gaining control, affiliation or holding of a target. collection is the trigger that a collection happened. Automatic collection on contact is not invented as an input action. |
| defend / evade | defend is an action operating a mechanism of protection, blocking or mitigation. evade is a confirmed evasive action. If ordinary move merely happens to avoid things, move is not recorded again as evade. |
| transform / modify_state | transform is switching form, type or function; modify_state is updating numbers, flags and the like. A decrease of health alone is not transform. Whether roles change is checked separately. |
| attach / capture | attach creates an attachment relationship between targets. capture is gaining control or holding. When both hold, they are recorded as separate effects with evidence. |
| absorb / reflect / destroy | absorb takes something in and incorporates it, reflect sends it back changing direction, affiliation and the like, destroy removes the target. Absorption or conversion into resources is not inferred from a bullet merely vanishing. |
| conversion / causal relation | conversion is a resource or state conversion from input to output. enables/requires are conditional relationships. Mere simultaneous increase or decrease is not a conversion. |
| automatic / continuous | automatic is firing without direct input, continuous is continuing over time. Holding to fire is continuous but not necessarily automatic. |
| score / advancement / termination | Adding points, advancing to the next stage and ending a given scope are kept apart. When one event causes several, they are linked by references. |

For other terms too, if ambiguity is found during the pilot, "definition, examples to include, examples to exclude" are added. The initial vocabulary is not taken as an all-purpose classification.

## Controllers, individuals, temporal order and carry-over

Add to `game.data.control`: `human_players: {minimum, maximum}` (integers or null), `participation: simultaneous / alternating / single`, `relationship: solo / cooperative / competitive / mixed` (fixed), and `controllers`. controllers is `{id, kind, controlled_entities, assignment, evidence_ids}`. The fixed kind values are `human` / `ai` / `system`, and assignment describes assignment and turn-taking conditions. The number of players is not equated with the number of player entities.

Ownership and affiliation are kept apart from the roles of entity types and expressed by owned_by and the like in object_relationships. Where needed, `binding` is `{subject_selection, object_selection, cardinality, description}`. The initial selection vocabulary is `triggering_instance` / `controlled_instance` / `owner_instance` / `all_instances` / `matching_instances`, and the fixed cardinality values are `one_to_one` / `one_to_many` / `many_to_one` / `many_to_many`. Values that cannot be confirmed are null. Changes of affiliation are recorded as updates of relationships, without requiring the entity type itself to be swapped.

Conditional rules and interactions may have an optional `execution`. Its form is `{phase, before, after, simultaneous_policy, cooldown, delay, evidence_ids}`. phase is the name of a confirmed processing step, before/after are typed references to rules and the like, and simultaneous_policy describes the processing when they hold at the same time. cooldown/delay are `{value, unit, starts_on, ends_on}` or null. Without evidence of time or trigger, nothing is filled in. The order of statements in code is kept apart from simultaneity in actual play.

Each state_variables record gets a `lifecycle`. Its form is `{reset_rules, carryover, evidence_ids}`. reset_rules is an array of `{on, refs, value, expression, description}`, with the initial on vocabulary `life_end` / `round_end` / `stage_end` / `run_end` / `run_start` / `manual_restart`. carryover is an array of `{across, preserved, conditions}`, across being `life` / `round` / `stage` / `run`, and preserved a boolean or null. For example, carry-over between stages is kept apart from saving between runs. Even when the initial value is known, it is not assumed that every reset trigger sets the same value.

## Quantities, spawning and randomness

Attributes dealing with quantities state the unit and whether they are absolute or a difference. effects get `value_mode: set / add / subtract / multiply` (fixed) as needed. Changes of positions and vectors indicate the target state, components and coordinate system. spawn records the entity type, count and rules for the spawn position. Internal units are not inferred from on-screen appearance alone.

Add `random_processes` to progression.data. Its form is `{id, target_refs, trigger, mechanism, outcomes, distribution, frequency, evidence_ids}`. The initial mechanism vocabulary is `random_selection` / `random_parameter` / `procedural_generation`. outcomes are the confirmed choices, distribution is `{kind, parameters, description}` or null, with the initial kind vocabulary `uniform` / `weighted` / `custom`. frequency is `{value, unit, expression}` or null. Fixed spawn cycles are not random; they are recorded in the trigger and execution of interactions.

Even if probabilities and seeds are unknown, if the random processing itself is confirmed, that fact and the unknown scope are kept. Observed frequencies from a few observations are not recorded as true probabilities. Using random numbers is kept apart from having confirmed the reachable results and distribution. Whether to adopt randomness in the initial Similarity is considered separately.

## Format of the survey scope and confirmation states

survey_scope is the following object.

- `target`: target platform/version/mode, code revision or distribution hash.
- `methods`: an array of `code_reading` / `document_reading` / `gameplay_observation` / `test_execution` (fixed).
- `inspected`: an array of references identifying source_id, files, functions, sections and observation sessions.
- `play_sessions`: an array of `{source_id, duration, reached, inputs, initial_conditions, trace}`. If not played, an empty array, stated as such. reached is the mode/stage reached, trace a reference to a saved record or null.
- `excluded`: an array of `{area, reason, detail}`. The fixed reason values are `not_yet_investigated` / `unavailable` / `cost_deferred` / `out_of_scope`.
- `limitations`: an array of strings such as unreached conditions, version mismatches and environmental differences.

coverage and claim.status are separate axes. If the sources were read through but a role change is a reasonable inference, coverage is confirmed and the claim inferred. If only one mode was read, partial. If surveyed but the sources do not settle it, unknown; if untouched, not_investigated. Absence is confirmed with an empty array, limiting the scope surveyed; if the game has no scoring at all, scoring is not_applicable with evidence kept.

The target of an absence claim is an item or a JSON Pointer, and the claim text says what was confirmed over what scope. The section's evidence_ids also connect to that evidence. Survey quality is not converted into a single confidence from numerical tallies of confirmation states alone.

## Vocabulary and checks

Existing generic classifications are preferred, and IDs, original names and classification terms are kept apart. If nothing existing fits, the original description and a classification candidate are kept. Terms specific to a single game are not adopted into the common vocabulary at once; applicability to several games is considered. Vocabulary changes keep a version and a mapping table.

The checks cover types, enumerated values, uniqueness of IDs, existence of reference targets, evidence references, required version information, reasons for inferences, the distinction between unknown and absent, confusion between variants, and meaningless duplication of the same phenomenon. Machine checks alone do not settle the validity of causality.

The initial pilot is 3–5 works. Candidates are PAKU PAKU (few inputs), TUMIKI Fighters (roles and relationships) and rRootage (mode differences). This is a proposed selection, and does not mean all works are surveyed. The state of existing pages and the sources are re-checked.

At the time of the proposal, the plan was to settle the JSON Schema, vocabulary, granularity and cost after the pilot before adding targets. The initial pilot implemented the 0.1 record foundation, but cost and application to all structures are unsettled. In the revision, stage 1 of all games proceeds according to the common check table above, and gaps in vocabulary and granularity are resolved under version control during the survey. Descriptions of the main rules and comparisons of the relational skeleton for the Atlas are kept apart, and the initial distance does not claim identity of conditions. The Atlas implementation follows the acceptance criteria of [the extension plan](../notes/history/atlas-plan-and-trials.md#aba-games-atlas-viewer-extension-plan).

## A complete record of a fictional game

The following is a fictional example for checking the format. It is not a survey result of a real work, nor a record of verifying official sources, code or play. It has `record_kind: synthetic_example` and is excluded from tallies of real data and from Atlas input. Real survey records are `record_kind: researched`.

### Fictional rules (source s1, example-1)

- E1: one person controls a piece with one button. In a fixed 2D display, cells 0, 1 and 2 are lined up horizontally. The piece is in cell 0, one point in cell 1, and one wall in cell 2.
- E2: each press of the button while alive advances the piece one cell to the right, and one turn passes. While not pressed, the state does not advance. There is no repeat by holding, no direction choice and no continuous movement.
- E3: when the piece enters the point's cell, the point is removed and the score increases by 1. There are no multipliers or other scoring events.
- E4: entering the wall reduces health by 1. At health 0 the run ends in failure, and later presses are not accepted. There are no separate units of life or stage within a run.
- E5: at the start of a run, position 0, health 1, score 0 and one point are initialised. There is no carry-over between runs. No implementation or runnable restart UI comes with these fictional rules.
- E6: E1–E5 are the whole scope of the rules; there are no role changes, ownership or attachment relationships, resource conversions, leftovers, time manipulation, stage progression, difficulty changes, randomness or use of special hardware. The process where collecting removes the point and increases the score is recorded as a reward event, not defined as an exchange of resources. The strategic relationship between score and survival and the assessment of derived patterns were not done.

confirmed in this example represents only the confirmation state within the fictional rules. partial shows the case where known scoring rules and unsurveyed relationship classifications are mixed, and not_investigated the case where pattern extraction has not started. The latter two are not converted into "no such feature".

The full record is in [example-step-standard.json](mechanics/example-step/example-step-standard.json) (schema_version and vocabulary_version 0.1). This document used to carry the full 0.1-draft version (about 840 lines), but it was removed as it overlapped with the file version. The only differences from the file version are the version notation (0.1-draft and 0.1), the addition of `variant_split_reason`, and one item added to the `targets` of one piece of evidence. The full draft version remains in this document at commit 56c5339.

Example summary: pressing advances the position, collecting adds a point, and touching a hazard causes loss of health and the end of the run. For comparison, input-driven movement, reward on contact and termination by health can be used. The only source is the fictional rules; implementation and play checks, the strategic relationship between score and survival, and interpretation patterns are unsurveyed.
