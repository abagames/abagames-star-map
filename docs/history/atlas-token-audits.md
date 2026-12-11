# Atlas token audits

The two audits that were at the root (`atlas-token-audit.md`, `atlas-omission-audit.md`) were merged into one. The text is unchanged apart from dates, and headings were moved down one level. The current specification is in [the Atlas specification](../atlas-spec.md).

| Chapter | Content | Main decisions of the author |
| --- | --- | --- |
| [Unsuitable and self-evident elements](#atlas-token-audit-unsuitable-and-self-evident-elements) | Tokens containing implementation convenience, self-evident duplication and commonplace elements | Remove the processing order `timing=sequence` (tokens-0.5), the target role of entities with other roles (tokens-0.6), remove conventions of recovery and retrying (tokens-0.7) |
| [Omitted characteristic elements](#atlas-token-audit-omitted-characteristic-elements) | Elements the tokens cannot express, measured against the author's mechanic tags (2023) | Action purposes and Mechanic tags (tokens-1.0), not counting restatements of purpose (tokens-1.1), `key_range` (tokens-1.2), fixes to individual records |

## Atlas token audit: unsuitable and self-evident elements

At the author's request ("can you check across the whole KB whether there are problems with unsuitable or self-evident elements like the ones we have been discussing?"), the stage 1 records and tokens the Atlas uses for comparison (feature `stage1-core-sets-v1/tokens-0.4`, 523 variants) were audited. The KB's prose pages (principles, writings and so on) were out of scope.

The problems found while checking trial 3 were of 4 kinds.

1. Implementation convenience: retrying in jsgame256
2. Self-evident and duplicated: input and action, picking up items and resource conversion
3. Commonplace elements
4. Shifts in the meaning of vocabulary: `timeout`, states of kind time, `destroy` expressing pick-up

From these 4 angles all tokens were listed mechanically, and starting from the most frequent, the record rows were read against the original sources. Records, outputs and the viewer were not changed in this audit.

"Fact" marks values counted from records and outputs, "Interpretation" the agent's reading, and "Decision" points for the author to decide.

### Summary

| # | Problem | Scale | Recommendation |
| --- | --- | --- | --- |
| 1 | The content of `timing=sequence` (shown as "Order matters") is the program's processing order within one frame | 254 variants (49%). 252 of 255 described rows are processing order | Remove from the Atlas tokens (records unchanged) |
| 2 | When an item the player picks up has the resource role, it becomes "The player destroys a resource" | 60 variants | Treat its display and naming the same as picking up a collectible (with a check of the original sources) |
| 3 | The target role held by the player's entity produces "A hazard destroys a target" and the like | 125 variants for "A hazard destroys a target" alone | Consider improving the display. Do not change the token definition (option d) |
| 4 | Self-evident duplication (kinds of action, existence of states, triggers of scoring) | Structurally everywhere | Handled in names, partly remaining. Double counting in distances stays as it is |
| 5 | Elements nearly all works have | 7 kinds at 90% or more | Stays as it is (already excluded from names) |
| 6 | `timing=duration` mixes play time and internal counters | 189 rows | Candidate for review on the record side (BACKLOG) |
| 7 | Internal timing (enemy spawn intervals and the like) falls under "The game changes a timer" | 111 variants | Stays as it is (cannot be told apart from real time limits) |

### 1. Implementation convenience: `timing=sequence` (recommended: remove from the Atlas)

**Facts**
- `timing=sequence` in Space/Time is made from the rows of the record's `time.data.timing_dependencies` whose category is `sequence`.
- 254 of 523 variants have it.
- Of the 255 described rows, 252 described processing order within one frame. Examples:
  - "update order stage→field→ship→bonus→shot" (2 works)
  - "wall spawn / advance scoring → wall movement / drawing → player movement / … → multiplier display" (UD CAVE)
  - "floors match before balls transition"
  - "point movement/new red draw before all line endpoint scroll and collision" (CROSS LINE)
- [The data plan](../../games/mechanics-data-plan.md) only lists `sequence` in the category vocabulary of `timing_dependencies`, without defining whether it is a rule where the player is asked for an order or the order of processing.
- In the survey, the results of checking which of the events in the same frame came first have been recorded in this field.

**Interpretation**
- Processing order is useful as information that supports the accuracy of the records. But it is not a feature of the rules the player experiences. As with retrying in jsgame256, implementation convenience has entered the comparison.
- 49% of works have it, so it does not appear in names (elements held by 30% or more of all are excluded from names). In distances, it brings the works that have it slightly closer.

**Estimated effect**
- Removing this token changes the 3 similar works for 64 of 523 (12%). The average overlap of the 3 is 0.96.

**Decision**: whether to remove it from the Atlas tokens (feature `tokens-0.5`, records unchanged). Rules where the player is asked for an order (for example input order, `sequence_sensitive` in `temporal_mode`) are in another field and are not affected. Whether to clarify the meaning of `sequence` in the data plan is a separate decision as KB maintenance.

### 2. Picking up the resource role (recommended: display and naming as for collectible)

**Facts**
- 60 variants have "The player destroys a resource".
- The rows extracted were pick-ups of coins, dots and bonuses (GRAVELER: coin-recovery, MONJUM: coin-collect, ZOOM IO: bonus-contact, CLEAN ROBO: collect-garbage, LEFT RIGHT HAND RULE: collect-dot).
- Triggers: collision 45, collection 5, proximity 4.

**Interpretation**: these are cases where the thing taken is recorded with the resource role rather than collectible, the same problem as decision 9 of trial 3. However, removal of a resource can also include things other than pick-ups (consuming or destroying resources).

**Decision**:
- After checking the 60 rows against the original sources, if they are pick-ups, display them as "The player picks up a resource".
- When choosing names, include them in the pick-up aspect.

### 3. Misreadings from splitting roles (recommended: consider improving the display)

**Facts**
- When one entity has several roles (for example player + target), tokens are made per role (the author's decision in trial 1, option d).
- In "A hazard destroys a target" (125 variants), most rows were "a hazard defeats the player" (DRUNK TILT: wall-hit, YOU HAVE ONE SHOT: bullet-hits-player, Blasnake: head-fatal).
- The same rows also produce "A hazard destroys the player".

**Interpretation**: as a token definition this is as intended. But from the display alone, it reads as if a target other than the player is destroyed.

**Decision**: whether to show the overlap of roles in the display. For example, add "(the player as a target)" to tokens of the target role made from the same entity as the player. The token definition is not changed.

### 4. Self-evident duplication (stays as it is, partly handled in names)

**Facts** (arising structurally from how records are made)
- Works with an input mapping (for example "Hold to attack") always also have the kind of action ("Can attack" and "Attack by input, …").
- Works with an interaction "… changes state X" always have "Tracks X". For example, all 103 works that change multiplier have "Tracks multiplier".
- Triggers of scoring ("Scores by collecting") and effects ("Collecting causes scoring") appear together in 29 works.
- Picking up items and resource conversion appear together in 95 of 110 works.

**Handled**: in names, input and action, and pick-up and resource conversion, are each treated as one aspect (reflections 3 and 9 of the decisions of trial 3).

**Remaining**
- In names, the duplication of triggers of scoring and effects remains (for example "Reaching a threshold causes scoring / Scores at a threshold").
- In distances, the same event is counted as 2 or more tokens.

**Interpretation**: duplication in distances is a property of the token definition set in trial 1, and works the same way for all works. Removing the "Tracks X" elements altogether changes the 3 similar works for 69% of works (estimate). They include meaningful elements such as "Tracks multiplier" (44%), so removing them altogether is not recommended.

**Decision**: whether names should treat triggers of scoring (Scoring) and `trigger_op=…|score` (Interactions) as one aspect.

### 5. Commonplace elements (stays as it is)

**Facts**: 7 kinds of elements are held by 90% or more of works.

| Element | Share |
| --- | --- |
| Real time | 99% |
| Time runs without input | 98% |
| 2D space | 96% |
| Tracks score | 95% |
| The playfield has edges | 94% |
| Tracks position | 93% |
| Continuous space | 89% (for reference) |

- In names, elements held by 30% or more of all are already excluded.
- Removing elements held by 90% or more from distances changes the 3 similar works for 37% of works (estimate).
  - This is because the Space/Time category becomes nearly empty, changing the number of categories that take part in the comparison.

**Interpretation**: these shrink distances uniformly as a common part with the same value in almost all works. Their effect on the ordering is not as essential as the size of the estimate above suggests. Removing them would also lose the clues that distinguish works with rare values (turn-based, 3D and so on).

**Recommendation**: stays as it is.

### 6. `timing=duration` (candidate for review on the record side)

**Facts**
- Of 189 rows, 62 contain words of processing order.
- Some rows describe play time: "the sooner you pick it up the bigger the points" (downward), "breaking another colour during this time raises the multiplier" (SPEED BARRIER).
- Some rows describe internal counters: "hit 60, -- every frame before drawing" (ORBIT GRAZER), "shot every 2 ticks" (SIDE SHOT BOOSTER).

**Interpretation**: many internal counters are also times the player feels, such as invincibility time and firing intervals, so they cannot be removed uniformly.

**Recommendation**: as a candidate for KB maintenance, decide whether to split the duration rows into "play time" and "implementation timing". The Atlas stays as it is.

### 7. Internal timing (stays as it is)

**Facts**
- "The game changes a timer" (`interaction=none|modify_state|state:time`) has 111 variants.
- Besides enemy spawn intervals (DARK SORT: spawn-timer, JUMP ON: enemy-spawn-clock) and time until an explosion (FLIPBOMB), it includes real time limits (CircleCycle: time-left 5000).

**Interpretation**: they cannot be told apart from the token. Spawn intervals are also rules that set difficulty and tempo.

**Recommendation**: stays as it is.

### What had no problems

- "A loss does not end the run" (282 variants, 54%): continuing after losing a life, only the multiplier dropping, and so on. All were rules of play.
- The main interactions of scoring and destruction by collision, collection and proximity ("The player scores", "A projectile destroys a target" and so on, the top 40 by count): the display matched the content of the record rows, apart from the display problems of 2 and 3.
- "The game destroys a target / hazard" (cleaning up things that left the screen): an item the author judged to stay as it is in trial 2, unchanged this time too.
- Rows containing words of retrying and initialising (51 variants): apart from the 5 jsgame256 works, they were rules of play, such as returning with a life system (restart-life, 36 rows), resetting stages and resetting multipliers.

### List of decisions

1. Whether to remove `timing=sequence` from the Atlas (recommended: remove).
2. Whether to check the 60 resource-role pick-ups in the original sources and treat their display and naming the same as collectible (recommended: yes).
3. Whether to add a note in the display to target-role tokens arising from split roles.
4. Whether names should treat triggers of scoring and effects of scoring as one aspect.
5. Whether to make the split of `timing=duration` rows and the meaning of `sequence` in the data plan candidates for KB maintenance (BACKLOG).

### Unsuitable and self-evident: method

The tallying scripts were made temporarily for the work and are not in the repository.

- Counted the occurrence rate of all tokens.
- Extracted pairs of tokens of different categories where 95% or more of works with one also have the other, with counts of 15 or more (76 pairs).
- Searched for words of retrying and initialising, and for effects that set the score to 0.
- Classified the `timing` descriptions by words of processing order (before/after, →, update order and so on).
- For the top 40 interaction tokens by count, checked record rows of randomly chosen works.
- The effect of removing tokens was estimated using the generator's distance function and neighbour ranking as they are.

### Reflecting the decisions

The author took all 5 items as recommended ("1. remove 2. yes 3. add 4. yes 5. yes").

1. **Removed `timing=sequence`**: generator 0.5.0, feature `tokens-0.5`. The 255 record rows are not made into tokens, and their number is kept in the manifest's `timing_sequence_rows_excluded`.
2. **Picking up the resource role**: 65 rows (60 variants) were checked in the records.
   - About 85% (55 rows) were pick-ups (coins, gold, bonuses, dots, air tanks and so on).
   - The rest were not pick-ups: cleaning up on returning (ZIG SABER), ramming and cutting (NO BULLET NO DEATH, COMET SLASH, Mu-cade), landing (Burger Stack, TEETER), blasting (TT FENCE) and so on.
   - They cannot be told apart from the token, so the display became "The player removes a resource (mostly pickups)". When choosing names they are included in the pick-up aspect (clusters `clusters-0.5`).
   - In many pick-ups the target has both the collectible and resource roles, and both tokens are made from the same row (the same as 3, from split roles).
3. **The "(the player)" note**: the generator now marks tokens made from another role of the player's entity (`player_entity` in the basis of `features.json`, `player_entity_tokens` in `variants.json`).
   - 155 variants and 748 tokens apply. By count: "A hazard destroys a target" 57, "A target scores" 52, "A target destroys a target" 32, "A target picks up…" 31.
   - In the details' reasons for similarity, rule structure and Compare, the viewer adds "(the player)" to tokens that have only this mark in that work's record.
   - In group names and cards, it is added when half or more of the holding works in the group apply (for example "A target scores (the player)").
4. **Triggers of scoring**: when choosing names, `score_trigger` and `trigger_op=…|score` are treated as one aspect.
5. **BACKLOG**: clarifying the meaning of `sequence` and how to split `duration` were added as candidates under "Verification and coverage".

**Values after rebuilding**
- Groups: fine level 36 (26 stable), middle 46 (15), coarse 38 (16)
- Correlation of rule volume and isolation: ρ=0.088
- Neighbour agreement of the projection (seed 42): 0.419 at k=3, 0.364 at k=10
- The figures in the reports of trials 1–3 stay as in the version of their time.

**Tests**
- `tests/atlas-build.py` got fixed examples for excluding `sequence` rows, the `player_entity` mark, and the aspect of triggers of scoring.
- `tests/mechanics.cjs` got the display of "(the player)" in the details and the resource wording. The direct-link test that depended on group IDs now chooses a stable group from the data.

### Addendum: removing the player by rules

**Facts**
- "The game destroys the player" (`interaction=none|destroy|player`) was in 24 works. 23 rows were triggered by state_threshold (falling or going off screen, losing footing, being boxed in, running out of fuel or energy, failing a match).
- All 24 works also had end conditions ending in failure. The breakdown is player_exit 16, collision 10, objective_failure 5, resource_depleted 4; one work may have several.
- In the records, there were 0 cases where an end-condition row referred to this removal row. The two are recorded as separate rules.
- Exception: the Burger Stack row (serve-burger) removes the stacked things when a burger completed as ordered is served; it is not a failure.

**The author's decision**: "Fix it" (both proposals adopted)

1. **Display**: "The player is removed by a rule (falling out, being boxed in, …)". To fit the Burger Stack case too, "removed" rather than "lost".
2. **Names**: when choosing names, this element and end conditions ending in failure (`termination=…|failure|…`) are treated as one aspect (clusters `clusters-0.6`).
   - After rebuilding, the composition and names of groups did not change. In h0.50-16, which uses this element in its name, end conditions ending in failure were not in the name to begin with.
   - In distances, both are still counted.

**Tests**: `tests/atlas-build.py` got a fixed example of this aspect.

### Addendum: time difficulty changes and the target role

The author's question: "Do the games with Timer decreases over play really decrease a timer? And isn't A weapon destroys a target self-evident?". 3 proposals were shown with the results of the investigation, and the author took them as recommended: "(a)(b)(c)".

**Facts (before fixing)**
- Of the targets of "Timer decreases over play" (`difficulty=decrease|state:time`, 72 variants), about 80% were waits until the next spawn (spawn intervals). The rest were effect durations (invincibility, power, explosions), time limits (B MATH, DRAFT LINE) and so on. No timer decreases.
- On the "increase" side (26 variants) too, 25 of 27 rows were changes that make waits shorter (the recorder used increase in the sense of "frequency rises"). The same phenomenon was split into 2 tokens. 2 rows had the elapsed ticks themselves as the target.
- For "A weapon destroys a target" (99 variants), in 95 variants the same row also produced "A weapon destroys an enemy / a hazard" and the like. The `target` role is an auxiliary role given broadly to things acted on (557 entities, 82% also with other roles), and the rule of making tokens per role (trial 1, option d) created duplicates. 1,684 target-role tokens were duplicates overall.

**Reflected**
1. **(b) Records**: [the record policy](../../games/mechanics-data-plan.md) defines direction as the direction of the target's value (for class time, the direction of the length of the wait, interval or duration). The original sources were reread, 25 rows were made decrease, and the 2 rows with ticks as the target were re-pointed to the value that changes (COMMANDMISSILE adds the computed firing interval as a state, with decrease; PONGPECTOR is an increase of the ball count). The interval of DANCE ON RADAR shortens and then returns, so it was made cycle. The list is the relevant item of [the mechanics records index](../../games/mechanics/README.md).
2. **(a) Display**: difficulty changes of class time are shown as "Waits and durations get shorter over play" (longer, cycle and adapt in the same form).
3. **(c) Tokens**: when splitting roles into single roles, `target` is dropped if the entity also has other roles (generator 0.7.0, feature `tokens-0.6`). Entities with only target keep it. Tokens that use the set of roles as is (resource conversion, role changes) were not changed.

**After rebuilding**
- `difficulty=decrease|state:time` 94 variants, `increase|state:time` 0, `cycle|state:time` 1.
- "A weapon destroys a target": 4 variants (entities with only target).
- Tokens with the "(the player)" mark went from 155 variants / 748 to 34 variants / 201. Many became direct forms such as "A hazard destroys the player".
- 3 similar works: changed for 88 of 522 (average overlap 0.94).
- Groups: fine level 33 (26 stable), middle 43 (10), coarse 40 (15). The stable groups of the middle level went from 15 to 10.

**Tests**: `tests/atlas-build.py` got a fixed example of the handling of the target role, and the fixed example of the "(the player)" mark was rebuilt with another role (shield). `tests/mechanics.cjs` got the wording of time difficulty changes, and the check of the "(the player)" display is now done on the rule structure.

### Addendum: conventions of recovery and retrying

The author's question: "It is surprising that Labyracer is near noiz2sa; is that reasonable?". The agent showed that the main cause of the closeness was the tokens of "temporary invincibility after a miss", and recommended listing tokens of the same kind. The author said "proceed as recommended". The generator, outputs and records were not changed in this audit.

**Facts (feature `tokens-0.6`, 521 variants)**
- The distance of Labyracer–Noiz2sa (endless) is 0.561. The interaction distance is 0.886, not much different from the median 0.929 between Labyracer and all other works. The closeness came from role changes (0.5; Labyracer's median 1.0), scoring (0.5; median 1.0), progression (0.33) and input (0.5).
- What they shared in role changes were the 2 tokens `transition=-{target}+{}` and `-{}+{target}`. These rare tokens are held by only 25–26 of 521 variants, and were made from rows where the ship cannot be hit: for 90 ticks after a miss in Labyracer, and for invCnt after being hit in Noiz2sa.
- For all tokens, the share of basis rows whose text has words such as invincibility, return, restart or respawn was counted. The tokens where rows of this kind make up 40% or more of the basis were only the 2 above (about half each) and 4 small ones with counts of 3–5. The convention is concentrated in these 2 tokens.
- **A: the player's invincibility after a miss or appearing**. Of the rows of the 2 tokens, 29 rows are of the player's entity. Of these, the following 10 variants / 20 rows apply: Noiz2sa (2 variants), Gunroar (4), A7Xpg, Labyracer, Hopway (including while dead and while showing the score), BADDALION (60 ticks after appearing).
  - The Titanion rows (3 variants / 6 rows) are "invincible on respawn or CLASSIC beam", mixing the invincibility of returning and a play mechanism (CLASSIC's beam) in one row.
  - The 2 LaserShield rows are a play mechanism, a shield put up with a button, so they do not apply.
- **B: grace right after enemies or bullets appear or fire** (`transition=-{}+{hazard}`). 9 rows, mixing play mechanisms and presentation.
  - Closer to mechanisms: the flight of SIDE SHOT BOOSTER's bombs, the spread of CRISS CROSS BOMB's explosions, the ripening of HOARD SPOUT's sparks.
  - Closer to presentation as warnings: PINCER ATTACK, DIE IN EXTENDING, PARALLAXIA, the ripening of PARSEC47's bullets, Blasnake's blinking on appearing.
  - Labyracer's enemy row is "appearing 120 ticks, or stunned by smoke", mixing grace and a play mechanism (smoke) in one row.

**Estimated effect** (using the generator's distance function and neighbour ranking as they are, excluding by row, the same method as for retrying in jsgame256)
- Removing the 20 rows of A: the 3 similar works change for 24 of 521 (average overlap 0.98). Labyracer–Noiz2sa becomes 0.64, and Noiz2sa drops out of Labyracer's 3. Including Titanion's 6 rows gave the same change in the 3.
- Instead Labyracer and PARSEC47 come closer (0.524→0.445). This time matches of B tokens take effect (Labyracer's enemy appearing / stunning, and PARSEC47's bullets ripening / being erased).
- Removing both A and B (29 rows): the 3 change for 39 (average overlap 0.97). Even so, Labyracer's nearest neighbour stayed PARSEC47 (0.524), because general matches in scoring (chain-type multiplier and scoring on destruction, distance 0 to PARSEC47), progression and input remain.

**Interpretation**
- A, like retrying in jsgame256 and the processing order (`timing=sequence`), is not play design but a convention to make things fair after a miss. As a rare token it pulls the works that have it strongly together. The reason to remove it matches the earlier decisions.
- For B, there are works where grace that reads as a warning is part of play, and it cannot be separated mechanically from either the token or the rows.
- Labyracer's closeness cannot be fully explained by the convention. No work corresponds to its central interactions, and it is 0.5–0.6 away from all works, so general matches decide its nearest neighbour. Even with the convention removed, its "similar works" stay shooting games.

**Decisions**
1. Whether to remove the 20 rows of A from the Atlas tokens (recommended: remove. Records unchanged. Added by row to the generator's exclusion table, feature `tokens-0.7`). Whether to split Titanion's 6 rows in the record into "invincibility on respawn" and "invincibility of CLASSIC's beam", then remove only the returning side (recommended: split and remove).
2. Whether to keep B as it is (recommended: as it is. Whether to split Labyracer's enemy row into grace on appearing and stunning by smoke in the record becomes a candidate for KB maintenance).
3. How to treat works with no close works. For works whose nearest-neighbour distance is large (for example 0.5 or more), whether to show "no close works (what is shared are general elements)" in the details' "similar works" and on group cards. Works that belong weakly to groups can be treated in the same way.

**The author's decision**: "Proceed as recommended. If there are no close works, show no close works. The note that what is shared are general elements is unnecessary"

1. **Removed A**: generator 0.8.0, feature `tokens-0.7`. 13 variants / 26 rows are excluded by row as `RECOVERY_INVULNERABILITY` and kept in the manifest's exclusion list (records unchanged).
   - Titanion's record was fixed first. In the original source (player.d), absence after being shot down and 240 frames of invincibility after returning are common to the 3 modes, and only in CLASSIC is the ship also invincible during B's capture beam and for 120 frames after returning the beam. 2 rows of beam invincibility (beam-target-off/on) were added to CLASSIC, and the original 2 rows were corrected to describe the invincibility of returning in all 3 modes. Only the returning rows are removed; CLASSIC's beam rows remain.
   - After rebuilding: the 3 similar works changed for 24 of 521. Noiz2sa's neighbours became PARSEC47, Titanion and rRootage. Labyracer left the group of Noiz2sa and PARSEC47 at the middle level and entered a stable group with BOUNCY BALLS, Blasnake and DIE IN EXTENDING. Groups: fine level 33 (26 stable), middle 43 (13), coarse 39 (14).
2. **B stays as it is**. Whether to split Labyracer's enemy row (grace on appearing and stunning by smoke) in the record became a candidate for KB maintenance (BACKLOG).
3. **Showing "no close works"**: the generator now outputs `close` per neighbour (whether the distance is under `close_limit`). The threshold was undecided (below), and the viewer was not changed yet.
   - In an estimate, 0.5, the example given, would make 208 of 521 (40%) "no close works". The median nearest-neighbour distance is 0.467. 114 (22%) at 0.55, 54 (10%) at 0.6, 16 (3%) at 0.65, 6 (1%) at 0.7.
   - After removing A, Labyracer's nearest neighbour is PARSEC47 (0.445), closer than the median. At any threshold, Labyracer does not become "no close works".
   - **Threshold**: the author chose 0.6 ("0.6"). `CLOSE_LIMIT = 0.6`. 54 of 521 (10%) are "No close games", and 1,309 of the 3 per work are shown. Features, distances, layout and groups do not change. The viewer shows only close works in the details and the lines on the map, and if there are none, shows only "No close games" (with no supplement such as "what is shared are general elements").


## Atlas token audit: omitted characteristic elements

From the author's question "is there a way to check the whole set of games for omissions of characteristic elements like this?" and the following instruction ("proceed"). The target is feature `stage1-core-sets-v1/tokens-0.9`, 521 variants. Records, the generator, outputs and the viewer were not changed in this audit.

[atlas-token-audit.md](#atlas-token-audit-unsuitable-and-self-evident-elements) is the audit that finds unsuitable and self-evident elements and **removes** them, with the record of reflecting it. This report goes the other way, looking for features of works that do **not reach** the tokens.

"Fact" marks values counted from records, outputs and the author's tags, "Interpretation" the agent's reading, and "Decision" points for the author to decide.

### The trigger: TAPE J and BOX SNAKE

**Facts**
- The 2 works share the same core: "while held the head extends, and on release the tail catches up automatically". Their Atlas distance was 0.900, and from TAPE J, BOX SNAKE ranked 195th of 520.
- The same extension and contraction was classified as `move` in the TAPE J record and `manipulate` in the BOX SNAKE record. The only token they share in Input and Actions is `signal=hold`.
- Actions tokens use only the classification of the action (`category`), `continuous` and `automatic`. effects (what changes and how) and conditions (`!input.isPressed` and the like) do not become tokens (`TOKEN_DEFINITIONS` in [build-atlas.py](../../scripts/build-atlas.py)).
- In an estimate, reading BOX SNAKE's extension as `move` made the distance 0.754 (about 18th). The remaining difference comes from interactions (turrets, bullets and balls versus terrain and fire), space (wrap and forced scrolling) and scoring.

**Interpretation**: the direct cause is that the same mechanism was put into different classifications by the surveyor. Behind it, the vocabulary has no term for extending and contracting.

### Considering the means

3 methods were tried.

1. **Fingerprints from the structure of records (not adopted)**. The actions' effects were extracted as "input situation (while held, while released, automatic) × action × class of the target state", making fingerprints that do not depend on classification terms.
   - What TAPE J and BOX SNAKE shared was only 2 things: "holding changes position" and "the same kind of thing changes while held and after release". 103 variants have the latter.
   - There were 444 pairs with close fingerprints but far tokens. The top ones were all general matches such as "holding changes speed".
   - The state classes are coarse (the extending length is scattered across `position`, `charge` and `body_size`), and "the body extends" does not survive as structure.
2. **Words of identifiers and formulas in the records (not adopted)**. Fingerprints were made from the names of actions, states and entities and the English words of formulas.
   - Most close pairs matched on subject-matter nouns (missile, wall, turret).
   - The similarity of TAPE J–BOX SNAKE was 0.064, sharing only `retract` and `head`.
3. **Matching against the author's own tags (adopted)**. Below.

**Interpretation**: finding omissions from the records alone is blocked by the coarseness of the record fields and by subject-matter words. An external criterion for "similar" is needed.

### An external criterion: the author's mechanic tags

**Facts**
- In 2023 the author classified their own action mini-games with tags by player, weapon, obstacle, field, rule and kind of action. The repository is [action-mini-game-mechanic-tags](https://github.com/abagames/action-mini-game-mechanic-tags), and the audit used commit `f2a12bdf2b75bfdb5f1424af9edf9bc653432170` (2023-03-04).
- At the time of the audit, this repository was only listed in [sources/repositories.md](../../../sources/repositories.md), and the content of the tags was not in the KB. By the author's decision (below), a fixed copy of the tags' source data (`src/*.csv`) was recorded in [sources/mechanic-tags-2023.md](../../sources/mechanic-tags-2023.md). The audit reads this copy.
- There are 110 tags and 159 tagged works, all corresponding to comparable variants in the Atlas.
  - Works were matched to the catalog by exact match of the play URL, then exact match of the title. PAKU PAKU and THUNDER have itch.io URLs in the catalog and matched by title.
  - When a work has several variants, the variant the Atlas lists first was used.
- `on_holding_extend` ("extend and spread things") is given to 10 works: GROWTH, TAPE J, PIN CLIMB, SCAFFOLD, TAPPUMP, B BLAST, TWIN P, T PUNCH, M JAMMING and SQUARE BAR. BOX SNAKE is not included (it may have been made after the tags were created, but this is unconfirmed).

#### Omissions: method
For each tag given to 3 or more works (72 tags), the following were measured.

- The average token distance between works with the same tag
- The best F1 when guessing the tag's works with one token (the population is the 159 tagged works)
- Compared with random groups of the same size (2000 times, with the group size as the random seed), the chance share of each (pw: share of groups at least as close, pb: share of groups getting at least the same F1)

Tags with both pw and pb over 0.05 were taken as tags the tokens cannot express. The script is [scripts/audit-omissions.py](../../scripts/audit-omissions.py) (standard library only, writes nothing). Two runs confirmed that the same input gives the same results.

#### Results

**Facts**
- The average distance among the 159 works is 0.853.
- 37 of the 72 tags could not be told apart from random groups, either by closeness or by a single token.
- 5 tags are at the boundary of the judgement (pw or pb 0.04–0.05): on_holding_rotate, on_got_item_reverse_state, player_inverted (these on the expressed side), player_scaffold, weapon_ray (on the side not expressed). In the first trial (500 times), the judgements of these 5 had swapped.

The 37 tags not expressed were divided by the content of the tags (the division is interpretation).

| Group | Tags (number of works) |
| --- | --- |
| Action types (10) | on_holding_stop (7), on_holding_thrust (10), on_holding_avoid (3), on_pressed_reverse_state (13), on_pressed_fall (3), on_pressed_attack (4), on_pressed_jump_into_another (4), on_got_item_spawn (4), on_got_item_power_up (6), on_tapped_location_locate (3) |
| Rules (7) | rule_physics (14), rule_chain (7), rule_time_limit (8), rule_geometry (3), rule_pass_through_gap (5), rule_proximity_bonus (5), rule_classify (3) |
| Behaviour of player, enemies and weapons (6) | obstacle_chase (4), player_automatic (4), player_reflect (7), player_scaffold (3), weapon_auto_aiming (4), weapon_ray (3) |
| Space and shape (11) | field_1D (8), field_lanes (7), field_pins (8), field_connected (4), field_press (3), field_rotate (3), field_gravity (5), player_bar (5), player_limited_vision (4), obstacle_fall (5), obstacle_well_up (5) |
| Subject matter (3) | field_space (5), field_weather (5), field_water (4) |

The 35 expressed tags, from easiest to guess, are on_sliding_move, on_pressed_shoot, on_pressed_jump, on_holding_shoot, field_bottomless, weapon_explosion and so on. All are guessed by a pair of input and action (for example `signal>action=press>attack`) or a rare interaction.

`on_holding_extend` falls on the expressed side in the judgement, but in substance is not expressed. pb is 0.02, but only the 3 `transform` works (GROWTH, PIN CLIMB, T PUNCH) contribute, and by closeness (pw 0.20) it cannot be told from chance. In only 1 of the 10 works does a work with the same tag appear among the 3 neighbours.

#### Variation in classification of action types

**Facts**: the breakdown of the action side of the input-and-action tokens (`signal>action=…`) held by the tagged works.

| Tag | Works | Action classification |
| --- | --- | --- |
| on_holding_extend | 10 | manipulate 5, transform 3, move / place / accelerate 1 each |
| on_holding_thrust | 10 | move 5, accelerate 3, rotate 2 |
| on_holding_stop | 7 | move 3, attack 2, accelerate / place 1 each |
| on_holding_rotate | 7 | move 3, rotate 3, transform / accelerate 1 each |
| on_pressed_reverse_state | 13 | manipulate 4, move 4, rotate 3, select 1 |
| on_pressed_jump_into_another | 4 | move 3, attach 1 |

One work has several actions, so totals can exceed the number of works. on_holding_extend and on_holding_rotate are on the expressed side in the judgement, but are listed as examples of the variation.

**Interpretation**
- The variation found in TAPE J–BOX SNAKE occurs across action types in general, not only in extending. For example, surveyors recorded "thrust by holding" both as "move" (move) and as "accelerate" (accelerate).
- The author's tags express what the action is for (thrust, stop, extend). The records' classification expresses the kind of movement (move, accelerate). The axes of the two divisions do not match.

#### A mismatch on the record side: field_1D

**Facts**: of the 8 works the author made one-dimensional fields, only PAKU PAKU and CHARGE BEAM have `dimensions=1d` in the Atlas. For the other 6 works (PORTAL J, PHOTON LINE, LASER FORTRESS, GRENADIER, PUMP PRESS, BAMBOO), the record's `space.data.gameplay_dimensions` (the dimensions of play, a field separate from the rendering dimensions `rendering`) is `2d`. 96% of all have 2d, so it is excluded from tokens.

**Interpretation**: the record policy already separates the dimensions of play from those of rendering. That the 6 works still became 2d is thought to be because the surveyor judged the dimensions including movements other than the ship (bullets, enemies, jumps), or because the definition differs from the author's "one-dimensional" (the ship's movement is limited to one line) (unconfirmed).

### Limits

- The tags are a classification as of March 2023, covering 159 works (about 30% of 521 variants). Later works (BOX SNAKE and others) are not included.
- The tags are not necessarily exhaustive. If works have a mechanism but lack the tag, the accuracy of guessing comes out low.
- Tags with 3–5 works have little power to be told apart from random groups. "Cannot be told apart" is not strong evidence of "not expressed".
- The meaning of tags relies on the author's descriptions and the agent's reading. The grouping of the 37 tags is interpretation.
- The subject-matter tags (space, weather, water) are considered outside the scope of the Atlas, which compares rules.

### Decisions

1. **The range of tags the Atlas should express**. Whether action types, rules and behaviour (23 tags) are omissions to express and subject matter (3 tags) is out of scope. What to do with space and shape (11 tags).
2. **How to express them**. There are these options.
   - (a) Make the author's tags a new Atlas category as they are. Reliable as the author's own classification, but the 362 variants without tags have no values and cannot be compared.
   - (b) Add an axis of the purpose of actions (thrust, stop, extend and so on) to the records' vocabulary, and fix the records. Works for all works, but requires rereading 521 records.
   - (c) For the classifications with large variation (move, manipulate, accelerate, transform), review the records against the tagged works. Small in scope, but without a new axis the variation recurs.
3. **field_1D**. Whether to make checking the `gameplay_dimensions` of the 6 works in the original sources, and clarifying in the record policy whose movement decides the dimensions of play, a candidate for KB maintenance (BACKLOG).
4. **Whether to bring the tags into the KB**. Whether to record the content of the tags (the 110 tags, their works and descriptions) as a source, a fixed copy in `sources/`. Now the repository is fetched for every audit.

### The author's decision

The author said "1. follow the proposal 2. b 3. yes 4. record them".

1. **Range**: the 23 tags of action types, rules and behaviour are omissions the Atlas should express. The 3 subject-matter tags (space, weather, water) are out of scope. The 11 tags of space and shape remain pending, as the proposal had not decided their handling.
2. **How to express**: (b). Add an axis of the purpose of actions to the records' vocabulary, and fix the records. The design proposal is below. Records and vocabulary are not changed yet.
3. **field_1D**: checking the `gameplay_dimensions` of the 6 works and clarifying the record policy were added to "Verification and coverage" in the BACKLOG.
4. **Recording the tags**: a fixed copy of the tags' source data was recorded in [sources/mechanic-tags-2023.md](../../sources/mechanic-tags-2023.md) and [sources/mechanic-tags-2023.json](../../sources/mechanic-tags-2023.json). It is generated by [scripts/collect-mechanic-tags.py](../../../scripts/collect-mechanic-tags.py). The audit script now reads this copy instead of fetching the repository. The results did not change before and after introducing the copy (the swaying at the boundary of the judgement was removed by fixing the handling of random numbers, as above).

### Design proposal for (b) (awaiting the author's confirmation)

**Facts** (premises)
- The records' action `category` ("3. actions" in [the record policy](../../games/mechanics-data-plan.md)) is 15 words expressing the kind of movement (move, aim, attack, …).
- Of the author's tags, the action types (6 groups such as `on holding:`, 37 tags) give 31 kinds as verbs: adjust angle, attack, avoid, change field, charge, defend, defenseless, detach, erase, extend, fall, flap, go forward, inhale, jump, jump into another, locate, move, pierce, power up, reverse state, rotate, select, select route, shoot, spawn, split, stop, throw, thrust, turn.
- The 3 tags of `on got item:` (when an item is taken) are not input; they happen in the pick-up interaction.

**Proposal**
1. Add the **purpose of actions, `purpose`**, to each actions row (for effects caused by pick-ups, to the effects of interactions). The value vocabulary uses the author's 31 verbs as they are. If several apply, an array. The existing `category` remains as the kind of movement.
   - Atlas tokens add `purpose=<value>` and the pair with input `signal>purpose=<signal>><value>`.
   - For actions that fit none of the 31 words, values are added by the author's decision, as with earlier vocabulary additions.
2. **The 13 tags of rules and behaviour** are not actions and cannot be expressed by 1. As a receptacle, there is a proposal to record, as vocabulary in a per-game field (for example `game.data.mechanic_tags`), the author's tags of the player, weapon, obstacle and rule groups (54 tags). This goes beyond the scope of (b), so it needs a separate decision.
3. **How to proceed**:
   - First, as a trial, add `purpose` to about 16 records: the 10 on_holding_extend works and the works found in the survey of extension (BOX SNAKE, CLEANER, TR BEAM, TROJAN DEFENSE, COUNTER B, TONGUE HUNTER), and rerun this audit to measure the effect.
   - If effective, extend to all 521 records.
   - For the 159 tagged works, a check script confirms whether that work's record has a `purpose` corresponding to each of the author's action tags.
   - Works where the author's tags and the records disagree are listed for the author to confirm.

**Decisions**
1. Whether the `purpose` vocabulary is the author's 31 verbs.
2. Whether to create a per-game field for the 13 tags of rules and behaviour (outside the scope of (b)).
3. Whether to start with the trial of about 16 records.

### Trial

The author's decision: "1. yes 2. create it 3. start with the trial".

#### What was done
- As vocabulary 0.6, the purpose of actions `purpose` (the author's 31 verbs) and the per-game `mechanic_tags` (54 tags of player, weapon, obstacle and rule; basis `author_index_2023` or `survey`) were added. The targets were [the vocabulary](../../games/mechanics/vocabulary.json), [the schema](../../games/mechanics/schema.json), the checker, and "1. game" and "3. actions" of [the record policy](../../games/mechanics-data-plan.md).
- `purpose` was added to 35 actions in 16 records (the 10 on_holding_extend works and BOX SNAKE, CLEANER, TR BEAM, TROJAN DEFENSE, COUNTER B, TONGUE HUNTER). For 12 records the author's tags were copied, and for the 4 records without the author's tags, one each was added by the surveyor's judgement. Values and reasons are in each record's claims (`c-purpose-20261106-*`, `c-mechanic-tag*-20261106*`).
- What was learned while making the records:
  - The author gives TR BEAM, with its extending beam, `inhale`, and COUNTER B `shoot`. Both were works I had grouped as extending.
  - In SCAFFOLD and TWIN P, the author's tag is an action "at the moment of pressing", but in the records the input corresponds to release. Which is right has not been checked (recorded in reasoning).
  - Some records (TAPPUMP, TR BEAM) merge the shrinking process into the same action as automatic movement. The record policy now says not to add it in that case.
- The Atlas generator was not changed, because until all records have values, only the trial records would have the new tokens. The Atlas was rebuilt to confirm that tokens, distances, layout and groups did not change (only the citations of evidence changed).

#### Estimated effect
The case of adding the new tokens was computed with the generator's distance function. Only the 16 trial records have the new tokens, so in comparison with all works the trial records would uniformly move away. So the comparison was made only within the 16 records.

| How expressed | TAPE J–BOX SNAKE (rank among 16 records) | Average distance among extending works | Average distance between extending works and TR BEAM / COUNTER B |
| --- | --- | --- | --- |
| Current | 0.900 (9th) | 0.822 | 0.786 |
| Add `purpose` tokens to Input and Actions | 0.865 (8th) | 0.812 | 0.797 |
| Make `purpose` a separate category (weight 1) | 0.820 (4th) | 0.808 | 0.808 |
| Same (weight 1.5, tags also 1.5) | 0.791 (4th) | 0.803 | 0.816 |
| Same (`purpose` weight 3, tags 1.5) | 0.696 (3rd) | 0.774 | 0.820 |

"Extending" here is the 14 records with extend in `purpose`.

**Interpretation**
- Mixing `purpose` into Input and Actions has almost no effect. Only 1–2 are added to dozens of tokens, and the share of overlap within the category (Jaccard) hardly changes.
- As a separate category it works. At weight 1.5 or more, extending works become closer to each other than to non-extending works.
- Even so, the distance of TAPE J–BOX SNAKE stays around 0.7. Interactions, space and scoring really differ, so this is considered a correct difference.

#### Decisions
1. **How to express it in the Atlas**. Whether to make `purpose` and `mechanic_tags` separate categories each, and what weights to give (in the estimate, 1.5 or more works).
2. **Extending to all records**. Add `purpose` to the remaining 505 records.
   - For the 149 records with tags (159 works, including works with several variants), copy the author's tags and map them to actions.
   - For the 356 records without tags, the surveyor judges from the original sources.
   - Per record, this means rereading the list of actions and the relevant parts of the original sources.
3. **The surveyor's judgement for `mechanic_tags`**. Whether the surveyor gives per-game tags to records without tags. If so, whether the Atlas treats them with the same weight as the author's tags. The surveyor's judgement has a wider range of interpretation than the purpose of actions.

### Extending to all records

The author's decision: "1. separate. Set the weights appropriately along the estimate 2. extend to all 3. add them by judgement. Adjust the weights appropriately".

#### Records
**Facts**
- All 521 records were moved to vocabulary 0.6. `purpose` was added to 858 actions (182 explicit, based on the author's tags; 676 inferred by the surveyor's judgement). Of the 902 manual actions, the 69 that fit none of the 31 words (menus, retrying, resetting the multiplier and so on) got none, with the reason in notes.
- The author's "when an item is taken" tags (power up, spawn, reverse state) were added to 13 pick-up interactions in 12 records.
- Per-game `mechanic_tags`: 212 of the author's tags were copied to 128 records. For works without the author's tags, 141 were added to 117 records by the surveyor's judgement, only those clearly supported by the records' entities, relationships and interactions (joined by a string, tails or companions in a row, grazing points, chains, rewinding time and so on).
- The material for judgement was each record's description of actions and interactions (written from the original sources in the second read); the original sources were not reread. The evidence claims cite the locations in the original sources that the action already cites (precedent: the duration clean-up).
- Matching against the author's tags found errors where the author's tags were attached to different works with only the same title (PILEUP of 2026, the Flash version of ORBIT MAN). Fixed by giving matches of the play URL priority over matches of the title.
- All 4 checks exit 0.

#### Where the author's tags and the records disagree (decision)
**Facts**: in the following 12 cases, the author's tags do not fit the content of the records. Values were given following the record's reading, and which is right has not been checked.

| Work | The author's tag | Record |
| --- | --- | --- |
| SCAFFOLD | on pressed: turn | input is release |
| TWIN P | on pressed: reverse state | input is release |
| JUMP ON | on pressed: select route | input is hold |
| NOT TURN | on pressed: select route | input is hold |
| BOTTOP | on pressed: jump | input is hold |
| SUB JUMP | on pressed: jump | input is hold |
| PARKING | on holding: thrust | holding changes the car's direction (made rotate) |
| UNCTRL | on holding: rotate | holding accelerates the ball upwards (made thrust) |
| ROLL S | on holding: avoid | holding stops shooting and scrolling; there is no action of avoiding |
| SHINY | on holding: move | holding makes rain fall; there is no movement |
| TILTED | on pressed: turn | the only press action is jumping |
| T LANES | on got item: spawn | there is no pick-up interaction |

**Interpretation**: the signal disagreements (6 cases) are thought to be because the records make fine distinctions of press and release, while the author's tags make broad distinctions of button operation (unconfirmed). The other 6 may be omissions in the records or differences in how the author tagged.

#### Atlas
**Facts** (generator 0.9.0, feature `tokens-1.0`)
- 2 categories were added: Purpose (`purpose=…`, `signal>purpose=…`, and `item>purpose=…` for pick-ups) and Mechanic tags (`tag=…`).
- Mechanic tags also makes tokens of the surveyor's judgements (inferred claims). Other categories still require explicit claims. The token's basis keeps that it is inferred.
- Mechanic tags are compared only when both works have tags, because the absence of a tag does not mean the absence of the mechanism.
- **Choosing the weights**: in estimates with varying weights, the following were compared, and Purpose 1.5, Mechanic tags 0.5 were chosen.

| Purpose / Mechanic tags | Works whose 3 similar works change | Of the 25 extending works, those with an extending work among neighbours | TAPE J→BOX SNAKE |
| --- | --- | --- | --- |
| 0 / 0 (previous) | — | 7 | 0.900 (195th) |
| 1 / 0.5 | 355 | 15 | 0.811 (27th) |
| 1.5 / 0.5 | 410 | 18 | 0.770 (17th) |
| 1.5 / 1 | 422 | 17 | 0.781 (19th) |
| 2 / 1 | 441 | 18 | 0.746 (11th) |

  - Purpose worked at 1.5 both in the trial and overall, and 2 improved it only slightly.
  - Raising Mechanic tags did not improve the cohesion of extending works. About 40% are the surveyor's judgements, so it was set low.
- Values after rebuilding:
  - The 3 similar works changed for 402 of 521 (average overlap 0.61).
  - "No close works" went from 51 to 56. `CLOSE_LIMIT` 0.7 was not changed.
  - Neighbour agreement of the projection (seed 42) at k=3 went 0.429→0.443, trustworthiness 0.845→0.863.
  - Groups: fine level 38 (stable groups 31→23), middle 55 (25→31), coarse 56→54 (25→26).
- Examples of neighbours: the 3 of BOX SNAKE (no author tags) are CIRCLE W, CLEANER and SQUARE BAR, works found in the survey of extension. TAPE J's are MAGNETIC PENDULUM, GRAVELER and BALL TOUR.
- Matching against the author's tags: tags not expressed went from 37 to 10. The remaining 10 are all field tags, a group not included in `mechanic_tags`.

**Interpretation**
- The improvement in matching is circular. For tagged works, both `purpose` and `mechanic_tags` were made from the author's tags. So 37→10 confirms that the author's tags entered the records; it is not independent evidence that the Atlas can now read mechanisms.
- The independent clue is the neighbours of works without the author's tags (BOX SNAKE and others). But those values come from the surveyor's judgement.
- Neighbours changed greatly. At a scale close to the previous tokens-0.9 (clean-up of common tokens, 477 of 521), the 2 new categories swapped the nearest works of many works.

**Tests**: `tests/atlas-build.py` got fixed examples of Purpose tokens, Mechanic tags accepting inferences, and the rule of comparing only when both have tags. All 9 browser tests exit 0 (external image fetching was blocked, so `tests/*.png` were restored).

#### Decisions
1. How to handle the 12 disagreements above: confirm with the author and fix the records or vocabulary, or keep them as they are.
2. Whether to add the 19 field tags (including 3 subject-matter and 11 space and shape) to `mechanic_tags`.
3. Whether to accept the large swap of similar works. Please judge by looking at the actual neighbours in the viewer.

### Decisions on the disagreements and the field tags

The author's decision: "1. the record's reading 2. add space but not subject matter 3. accept".

#### Records
**Facts**
- **The 12 disagreements**: kept at the current values following the record's reading. [The data plan](../../games/mechanics-data-plan.md) now says that when the author's tags disagree with the record's reading, the record's reading is followed, and the author's per-game tags are copied without deletion.
- **Field tags**: the 16 field tags of space and shape were added to `mechanic_tags` of vocabulary 0.6 (70 tags in all). The 3 subject-matter tags (space, water, weather) were not. 0.6 was uncommitted, so the values were added to the same version without raising it.
  - The author's tags: 101 copied to 81 records. The 14 subject-matter tags were not copied.
  - The surveyor's judgement: 199 added to 163 records of works without the author's tags. By count: outpost 54, bottomless 40, spike 25, 3D 21, floors 16, lanes 8, 1D 6, rotate 5, holes 5, roughness / pins / gravity / connected 4 each, press 3. regenerate and multiple were not used.
  - The material for judgement was the records' descriptions of space (`space`), end conditions and entities; the original sources were not reread. The evidence claims are inferred, with the reasons in reasoning.
- **Where the lines were drawn** (the surveyor's judgement):
  - outpost was read as the author's description, "an end condition other than the player being defeated": enemies or things reaching a place, losing what you protect, misjudging and so on. Those with only running out of time were not included.
  - bottomless is where the controlled thing (the ship, a carried thing) falling off the bottom of the screen is failure. Flying types that fail on leaving at either top or bottom were included.
  - spike is where touching things drawn as terrain, walls or spikes is failure. Those with only the outer walls were not included.
  - 3D is played in a view with depth. Works rendered in 3D but with a 2D play surface (rRootage, PARSEC47, Gunroar and others) were not included.
  - gravity is where there is a source of attraction (a planet, a black hole, magnetic poles); ordinary falling was not included.
- **The checker**: the baseline record for the self-test (PAKU PAKU) had become 0.6, so the check rejecting new values in old vocabulary no longer worked. It was fixed to check after returning the baseline to the 0.1 form. All 4 checks exit 0.

#### Atlas
**Facts** (still tokens-1.0, Mechanic tags weight 0.5)
- Weights of 0–1 were estimated. Of the 25 extending works, those with an extending work among neighbours were 19 at 0, 18 at 0.5 and 17 at 1. Raising it increases the swapping of neighbours (counted as in the estimate, compared with before adding the field tags: 131 at 0.5, 207 at 1), so it stayed 0.5.
- Compared with before adding the field tags, the 3 similar works changed for 113 of 521 (average overlap 0.92). Compared with before tokens-1.0, 406 (0.60).
- "No close works" went from 56 to 62. `CLOSE_LIMIT` 0.7 was not changed.
- Neighbour agreement of the projection (seed 42, k=3) went 0.443→0.434, trustworthiness 0.863→0.877.
- Groups: fine level 35 (27 stable), middle 54 (29), coarse 52 (24).
- Examples of neighbours: BOX SNAKE stays CIRCLE W, CLEANER, SQUARE BAR. TAPE J became MAGNETIC PENDULUM, BALL TOUR, GRAVELER.
- Matching against the author's tags: tags not expressed went from 10 to 3. The remaining 3 are subject-matter tags (weather, water, space), a group put out of scope.

**Interpretation**
- 10→3 is also circular, as last time, because for tagged works the field tags were copied from the author's tags.
- Among the surveyor's judgements, outpost and bottomless are many. outpost has a wide range in the author's description, and the count changes greatly with the reading (20 of 159, 13%, among the author's works; 54 of 362, 15%, by the surveyor's judgement).

**Tests**: `tests/atlas-build.py` got fixed examples that TILTED's field tag becomes an explicit token, and that subject-matter tags do not become tokens. All 10 browser tests exit 0 (`tests/*.png` were restored).

#### What remains
- The 676 purposes and 340 tags judged (inferred) by the surveyor were given from the records' descriptions and have not been checked in the original sources ([BACKLOG](../../../BACKLOG.md)).

### Cleaning up tokens with overlapping meaning (tokens-1.1)

From the author's question "check whether this token addition has created tokens with nearly the same meaning" and the following decision "1. remove as recommended 2. keep as is".

#### Check
**Facts** (tokens-1.0, tokens held by 3 or more works)
- There were 33 pairs with a token of the 2 new categories where the Jaccard of the sets of works holding them was 0.75 or more. All were Purpose tokens; there were none in Mechanic tags (the largest were field:1D and the one-dimensional space at 0.53, outpost and termination by failure of an objective at 0.54, weapon:chase and the relationship of bullets aiming at enemies at 0.57).
- The overlaps were of 3 kinds.
  1. **Restating another category**: of the 891 purposes given to actions, 454 only restated the action's classification (movement→move 192, attack→shoot / attack 110, acceleration→thrust 48, aiming→adjust angle 25, placing→locate 24, rotation→rotate 24 and so on). Records whose purposes are all such restatements are 206 of the 510 records with purposes. So Input's "input→action" and Purpose's "input→purpose" were attached almost in step to the same works (for example relative motion→move, matching in 12 works).
  2. **Within Purpose**: for a purpose tied to a single input only, "purpose" and "input→purpose" are attached to nearly the same works (hold→charge, press→flap and so on). This is built the same way as Input's "input" and "input→action".
  3. **Effects of pick-ups**: "with an item …" is attached to the same works as "purpose …" (power up 6 works, spawn 3 works), because in the current records that purpose arises only from pick-ups.
- In estimates, removing any of them did not change the cohesion of extending works (18 of 25) or the distance TAPE J→BOX SNAKE (0.770).

#### The author's decision and how it was reflected
- Remove 1; keep 2 and 3 as they are.
- Generator 0.9.1, feature `tokens-1.1`: purposes that only restate the action's classification do not output "input→purpose" (`signal>purpose=…`). The mapping is `CATEGORY_RESTATED_BY_PURPOSE` (move→move, aim→adjust angle, place→locate, rotate→rotate, attack→shoot / attack, select→select, detach→detach, defend→defend, evade→avoid, accelerate→thrust). `purpose=…` remains. "input→purpose" for purposes that differ from the classification (for example jump on a movement action) remains too. Records were not changed.
- Purpose tokens went from 1,776 to 1,285 overall.

**Facts** (after rebuilding)
- Weights were estimated. At Purpose 1.5 the extending works' neighbours were 18, at 2 21, at 2.5 23. The swapping of neighbours (compared with before the clean-up) was 197 at 1.5 and 288 at 2. This measure improves the more the weight is raised, so what counts as good is circular. So it stayed 1.5.
- Compared with before the clean-up, the 3 similar works changed for 183 of 521 (average overlap 0.86). "No close works" went from 62 to 58.
- Neighbour agreement of the projection (seed 42, k=3) went 0.434→0.427, trustworthiness 0.877→0.873. Groups: fine level 37 (26 stable), middle 55 (35), coarse 54 (29).
- The 3 of BOX SNAKE, TAPE J and rRootage did not change.
- Matching against the author's tags: tags not expressed went from 3 to 4. The one added is "place at the pointed position" (on tapped location: locate, 3 works). MAKE MAZE and VH WALLS have the action classification place, so "input→purpose" is no longer output (Input's "pointed position→place" remains). T HANOI, on the other hand, has the classification manipulate, so its "input→purpose" remains. The only token joining the 3 works is now "purpose: locate".

**Interpretation**: "place at the pointed position" of MAKE MAZE and VH WALLS is expressed on the Input side and is not lost. What looks weak is the link to a work with a different classification (T HANOI). As a result of removing restatements, this is considered within acceptable bounds.

**Tests**: `tests/atlas-build.py` got a fixed example where rRootage's restated "input→purpose" (hold→shoot, direction→move) is not output, while a purpose different from the classification (hold→erase) remains. The 4 checks, the Atlas test and all 10 browser tests exit 0 (`tests/*.png` were restored).

### The two METEORITEs

From the author's question "aren't the two METEORITEs similar?" and the following decision "1. add it 2. align them 3. consider adding a token for using the whole keyboard, including typingcommand and others".

**Facts**
- The Zaurus version (`meteorite`) and the PC-6001 version (`meteorite-pc6001`) both have a key layout corresponding to areas of the screen, shoot down the meteorites in the area of the pressed key, and end on the damage from meteorites reaching the ground. Their distance in tokens-1.1 was 0.837, 33rd–35th from each other.
- Why they were apart:
  - That key positions correspond to screen positions was only in the text of the input device's `original_name` and `boundary_scope`, and the signal was `press` for both.
  - Inconsistent judgements by the surveyor: the Zaurus version lacked `field:outpost` (the interaction `impact`, where a meteorite reaching the ground reduces lives, was overlooked), and the purpose was shoot for the Zaurus version and attack for the PC-6001 version.
  - Real differences: 3D or a grid of characters, whether there is scoring and success after 15 stages, a laser from the sight or a blast directly in the area, whether damage to the town remains and heals over time.
- By the author's decision, `field:outpost` (basis=survey) was added to the Zaurus version, and the PC-6001 version's purpose was aligned to shoot. After rebuilding the distance is 0.757, 9th from the Zaurus version and 12th from the PC-6001 version. It is further than the estimate (0.692, 2nd) because the PC-6001 version's action classification is attack, so in tokens-1.1 "input→purpose" (press→shoot) is not output as a restatement. The 3 similar works changed for 3 of 521.
- Current neighbours: the Zaurus version has Laser Command, typingcommand and BOUNCY BALLS; the PC-6001 version typingcommand, CIRCLE TRIANGLE CROSS and Sensya.

#### Input using the whole keyboard (considered)
**Facts**: 114 records have keyboard as an input device. Most are arrow keys (arrows, WASD) and a few buttons. The records where choosing the key is itself the content of the operation are the following 6 works, all with the signal `press`.
| Work | How keys are used |
| --- | --- |
| METEORITE (Zaurus) | Each key corresponds to a sight position on screen (top 3 rows × 10 columns and a bottom row × 7 columns) |
| METEORITE (PC-6001) | 24 keys correspond to areas of 6 columns × 4 rows |
| typingcommand | Press the key of the letter on an enemy missile to intercept it |
| DIGI10 | Enter numbers with the number keys 1–9 |
| CONSOMATON | Type letters to edit rules |
| Inf-regex-q | Type a regular expression in an input field |

The author's decision: "1. B 2. into 0.6 3. the 6 works".

**Facts**
- An optional `key_range` (value `whole_keyboard`) was added to signals in vocabulary 0.6 ([the data plan](../../games/mechanics-data-plan.md)). category stays `press`. Whether position or letters is written in the signal's notes. The evidence claim is explicit and cites the location in the original sources the signal already cites.
- It was given to the signals of the 6 works above.
- Generator 0.9.2, feature `tokens-1.2`: `key_range=whole_keyboard` was added to Input. The viewer shows "Uses the whole keyboard (the key chosen matters)".
- After rebuilding, the 3 similar works changed for 5 of 521 (sort-war, soniper, MAZTIC, BLINK SCOPE, MOLE N; in each, one of the 6 works dropped out of the neighbours). The distance between the METEORITEs went 0.757→0.752.
- `tests/atlas-build.py` got a fixed example where this token is given only to the 6 works. The 4 checks, the Atlas test and all 10 browser tests exit 0.

### Checking mistaken purposes of actions

From the author's question "are there other likely mistakes similar to shoot and attack?" and the following decision "R WHEEL is correct with jump + shoot. BallBlast follows B BLAST. The rest as recommended. Check the other families too".

#### The shoot / attack family
**Method**: for actions whose purpose is shoot, attack, erase, throw or pierce (about 150), the records' effects (whether they produce something with the projectile role, or destroy on the spot) were compared with the definitions of the author's tags. Definitions: shoot is "fire bullets", attack is "attack enemies that come within range, such as by extending a weapon", erase is "remove the things within a range". As examples the author gave themselves, SIGHT ON, which makes an explosion at the sight position, is shoot; BOMB UP, which makes an explosion around itself, is attack; B BLAST, which widens a range by holding and erases on release, is erase.

**Facts** (what was fixed; all inferred by the surveyor's judgement, with the reasons in the claims' reasoning)
| Work (action) | Before | After | Basis |
| --- | --- | --- | --- |
| Gunroar (firing the spear) | attack | shoot | fires a projectile |
| THRUST STRAFE (flames) | attack | shoot | fires 5 flame bullets |
| ZIG SABER (sword and shockwave) | attack | attack / shoot | cuts with the sword and also fires a shockwave bullet |
| STAR EATER (release to explode) | attack | erase | erases on release within a range set by the amount charged (the same form as B BLAST) |
| GRAVITY WELL (wave) | shoot | change_field | confirmed in the original source: "[Tap] Anti Gravity Pulse". The wave pushes black holes away and also pushes planets the other way. It destroys nothing |
| PULSE PIPER (hold) | charge | charge / extend | confirmed in the original source: the upper and lower gap widens by the amount charged, letting it pass obstacles |
| PULSE PIPER (release) | shoot | none | confirmed in the original source: the amount charged becomes the score of the next point, and the gap only returns. Fits none of the 31 words (written in notes) |

- Not changed: R WHEEL (jump / shoot, correct by the author's decision), BallBlast (erase, follows B BLAST by the author's decision), the PC-6001 METEORITE (shoot, the same form as SIGHT ON). Those producing shots without the projectile role (B WALLS and others), shooting that tests hits without flying bullets (RICOCHET PINS), releasing a charged shot (Torus Trooper, PARSEC47), explicit values from the author's tags (COUNTER B, D MISSILE, SIGHT ON, LINE B and others), and DIMCOM (attack), which explodes the fired bullet on the spot, were also judged reasonable.
- The Atlas was rebuilt, and the 3 similar works changed for 17 of 521. The 4 checks, the Atlas test and all 10 browser tests exit 0.

#### Other families (check, decisions)
**Method**: pairs of words divided by the author's definitions were compared with the records' "continuous or once" (continuous) and effects (whether speed or position changes, what direction is reversed). The examples the author gave explicitly were used as clues for drawing the lines.

**Facts**
- **turn and reverse_state**: in the author's explicit examples, an action reversing the direction the ship travels is turn (THUNDER, TWHOLS, SMILY ANGRY, EMBATTLED, D LASER), and an action reversing the direction of a thing or attribute is reverse_state (the sign of the tilt in TEETER, WIPER, T LANES). In the surveyor's judgements, actions reversing the direction of rotation of something that keeps rotating were reverse_state in CLOCK TURRET, ROLL HOLD, TROJAN DEFENSE and JUGGLING CHAIN, but turn in INVINCIBLE MAN (turn-direction), ORBIT GRAZER (orbit-direction) and PERISCOPE PING (turn-direction).
- **rotate and turn**: by the author's definitions, rotate is "hold to rotate" and turn is "press to change direction by 90° or 180°". Actions that rotate by one step per press were rotate in ENVIRON (a piece by 90°) and METEO PLANET (the planet by 90°). PHOTON LINE has the same form, but the author's tag is on holding: rotate, so it stays as an explicit value.
- **thrust and move**: by the author's definitions, thrust is "accelerate forward or up with inertia", and move is "moves while pressed, with speed increasing". HOPPIN HAZARDS (grows and rises / shrinks and falls) and NEON POLLINATOR (glows and rises / dims and falls), which move the position directly rather than the speed, were thrust.
- The 19 actions that get faster with holding (classification accelerate) and were given move have the same form as on holding: move, which the author gave to BALLS BOMBS, BS FISH, NOT TURN and CLEAN ROBO, and were judged reasonable.
- jump and flap: there are 40 jumps with no ground condition, but the author's definition includes "can jump many times", and none corresponded to flap, which keeps accelerating upwards in the air.
- For select, locate, detach, stop, defend, avoid and the others, no contradiction with the classification was found.

The author's decision: "fix the candidates".

**Facts**: fixed as follows (all still inferred by the surveyor's judgement, with the reasons in the claims' reasoning).
| Work (action) | Before | After |
| --- | --- | --- |
| INVINCIBLE MAN (turn) | turn | reverse_state |
| ORBIT GRAZER (reverse) | turn | reverse_state |
| PERISCOPE PING (fire-turn) | shoot / turn | shoot / reverse_state |
| ENVIRON (rotate) | rotate | turn |
| METEO PLANET (advance-quarter) | rotate | turn |
| HOPPIN HAZARDS (grow-rise, automatic shrink-fall) | thrust | move |
| NEON POLLINATOR (glow-rise, automatic dim-fall) | thrust | move |

The Atlas was rebuilt, and the 3 similar works changed for 27 of 521. The 4 checks, the Atlas test and all 10 browser tests exit 0.

### SINE CIRCUS and SIN CAR, the action classifications transform and manipulate

The author's question: "Is the fact that SIN CIRCUS and SIN CAR are not very close due to things like the difference in scroll direction?"

**Facts**: the distance was 0.880; from SINE CIRCUS, SIN CAR was 36th, and the reverse 95th. The contribution of the scrolling difference (Space/Time) was 0.10, and aligning it would only bring it down to 0.78. The large ones were Interactions, Role transitions and Purpose (0.15 each). There was no token expressing the core of both works (the ship travels a sine path automatically, and the player only changes the shape of the path). The action classifications were split into transform (SINE CIRCUS) and manipulate (SIN CAR), and SIN CAR's action had no purpose.

**Facts**: transform and manipulate had no written definitions, and among 155 manipulate and 25 transform actions, the same extending and reversing were scattered across both (extending actions were manipulate in BOX SNAKE, TWIN P and CLEANER, and transform in SLIME STRETCHER, T PUNCH and PIN CLIMB).

The author's decisions: "First commit the current state. Then think with 1." (1. being the proposal to give SIN CAR the purpose extend); on proposal B, to decide the boundary and reassign, "proceed with B"; and on TAPE J, which needed a decision, "tape j is transform".

**Facts**: the boundary was set as follows and written in the data plan. transform is an action that changes the size, length, shape, colour or phase of the body of the ship or a thing (including attached arms, tongues, strings and lines). manipulate is an action that changes other states (path, gravity, cells of the field, speed, time, viewpoint, multiplier, progression), and the reach of effects (selection range, interference range, detection ring, beam range, counterattack arc) also goes here. Actions where the change of shape is only a by-product of charging, slowing or pushing in stay manipulate following the main function shown by purpose (STAR EATER, PULSE PIPER, MONKEY T, TORNADO TWISTER, NEON POLLINATOR, RICOCHET PINS).

| Before | After | Actions |
| --- | --- | --- |
| transform | manipulate | SINE CIRCUS (stretch-curve: spacing of the path), REV GRAV (reversing gravity), EXVERT (reversing the dots of the field) |
| transform | attack | DIMCOM (detonate: removes the bullet and produces an explosion) |
| manipulate | transform | BOX SNAKE (stretch, auto-retract), CIRCLE W (expand, auto-shrink), PHASERUN (grow, resize), CLEANER (extend), SQUARE BAR (grow), TWIN P (stretch), TAPPUMP (pump), TONGUE HUNTER (retract), GRAVITY BOMB / IN AND OUT (pulse-body), SPRINGING (restore-body-height), NS CLIMB (reverse: switching poles read as a phase like colour), VINE CLIMBER (deform-vine) |
| move | transform | TAPE J (pull, retract) |

SIN CAR's set-frequency was given the purpose extend. All are inferred by the surveyor's judgement, with the reasons in the claims' reasoning.

**Facts**: the Atlas was rebuilt (the generator and feature versions unchanged), and the 3 similar works changed for 40 of 521. SINE CIRCUS and SIN CAR are 0.762, 3rd and 5th from each other. TAPE J and BOX SNAKE are 0.637, 2nd and 5th from each other (the pair that started this audit). kNN agreement (k=3) is 0.4197, trustworthiness 0.874. The 4 checks, the Atlas test and all 10 browser tests exit 0.

### BallBlast and B BLAST

The author's question: "Are ball blast and b blast far apart?"

**Facts**: the distance was 0.778; from BallBlast, B BLAST was 3rd, and the reverse 11th. They share the purpose erase, absolute position and press input, destroying obstacles with a weapon, points for the number erased, and ending on failure of the objective. The large differences are B BLAST's "press to place the centre → hold to widen → release to erase" (Purpose, Input, Actions) and the ball behaviour that fills B BLAST's record (Interactions), judged reasonable as differences of rules.

**Facts**: the representative work of the author's tag `obstacle:well up` is B BLAST, but it was not given to BallBlast, where white balls well up from below and pile up. The surveyor's judgement had given only `field:outpost`. Conversely B BLAST has no `field:outpost` (it ends when the balls reach the ceiling), but for works the author tagged, the rule is to copy the author's tags, so it is not added.

The author's decision: "Give ballblast the 2. ballblast's ring does nothing on contact, so it is not the player"

**Facts**: BallBlast was given `obstacle:well up` and `rule:physics` (basis=survey, inferred). The roles of the ring blast-ring went from `player` and `weapon` to only `weapon` (quoting the author's statement in the claim's reasoning, explicit). The classification `aim` and purpose `move` of the action moving the ring stay. The Atlas was rebuilt, and only BallBlast's 3 similar works changed, with B BLAST (0.752) 1st. From B BLAST, BallBlast is 5th. The 4 checks, the Atlas test and all 10 browser tests exit 0.

### BOXINBOX and Noiz

The author's question: "Why is boxinbox near noiz?"

**Facts**: the distance is 0.509, and from BOXINBOX, Noiz (Java and Palm versions) is 1st. Input (moving the ship by mouse position), Resource conversion (has a level) and Purpose (purpose move) each reached distance 0 by an exact match of few tokens, taking 3.5 of the total weight of 9.5. Interactions, Space/Time and Scoring share nothing, and Progression shares only "has levels". Role transitions and Mechanic tags are empty in both and not compared. The substance of both works (nested boxes and rotating gravity, bullet patterns) is all on the differing side.

**Facts**: estimates with the generator. Lowering the weight of categories with few tokens (proportionally when the union is under 3 / under 5) makes this pair 0.649 / 0.709, with Noiz 4th from BOXINBOX; the 3 similar works change for 414 / 471 of 521. Counting common tokens lightly (IDF-weighted Jaccard) gives 0.503, 2nd, with 394 changing. All of these swap the whole greatly while this pair stays close. BOXINBOX has no more similar work (3rd and below are around 0.56), so it was seen as an isolated work's 1st place, and not changing the generator was recommended.

**Facts**: there were no tokens expressing BOXINBOX's features. Of the author's tags, `player:multiple`, `field:gravity` and `field:multiple` were read as applying. Mechanic tags are compared only when both have tags, so adding them does not change the distance to Noiz (estimated).

The author's decision: "Add the tags"

**Facts**: the 3 were added (basis=survey, inferred). The Atlas was rebuilt, and only BOXINBOX's 3 similar works changed (3rd went from WALLALL to SKI GAME). The 4 checks, the Atlas test and all 10 browser tests exit 0.

### FROM FOUR SIDES and FROM TWO SIDES

The author's question: "Are from for sides and from two sides far apart because their controls differ?"

**Facts**: the distance was 0.640; from FROM FOUR SIDES it was 21st, and the reverse 24th. The contribution of the input difference (arrow keys and mouse position) was 0.125, not the main cause. The large one was Interactions (0.17), where the same mechanism was recorded in different ways. The only thing expressing the core of both works (getting through the gaps of arrows coming in rows) is the author's tag `rule:pass through gap`, which FROM FOUR SIDES did not have (a work without the author's tags).

The author's decision: "Do both 1 and 2" (1 being adding the tag, 2 rereading the original sources and aligning the inconsistent records).

**Facts**: the stored original sources of both works (FROM FOUR SIDES's Main.hx, FROM TWO SIDES's main.js) were reread, and FROM TWO SIDES's record was fixed as follows.
- Arrows: bullets flying in rows from outside the top and bottom edges, with no shooter. Like FROM FOUR SIDES's arrows and Noiz's bullets, made `hazard` / `projectile` (inferred).
- safe-band: a band with only x and vx, with no drawing or contact test. As the record's note says, it is not a terrain object, so its role was removed, aligning with FROM FOUR SIDES's safe-area (inferred). Rows of arrows are spawned by the `nextArrowTicks` timer, so the actor was made null, and safe-band moved to the condition of the gap (explicit).
- The 2 rows of band and arrow movement done unconditionally every frame had their trigger changed from `state_threshold` to null (the convention, explicit).
- Field edges: from `bounded` / `unbounded` to `bounded` only. Aligned with FROM FOUR SIDES and the many records (385 records with only bounded) that do not make removal of arrows off screen alone unbounded (inferred). The use of unbounded across all records (60 records use it together with bounded) is not aligned, and was not dealt with this time.
- Difficulty: the record had only a rise of a generic `difficulty`, but in the original source it affects the width of the gap in the row (`rnd(10,40)/sqrt(difficulty)+10`), the interval between rows (`rnd(60,90)/sqrt(difficulty)`) and the speed of the arrows (`difficulty*2`). 2 states (gap-width, wave-wait) and 3 difficulty changes were added (explicit). These are the same 3 effects as in FROM FOUR SIDES.
- The difference in scoring (FOUR per arrow passing off screen, TWO per arrow spawned) and in the handling of contact (FOUR removes the ship, TWO only ends) follow the original sources and were not changed.

FROM FOUR SIDES was given `rule:pass through gap` (basis=survey, inferred).

**Facts**: the Atlas was rebuilt, and the distance is 0.408, 1st for each other. The remaining differences are Input (input), Scoring (the trigger of scoring) and Interactions (handling of scoring and contact), all differences according to the original sources. The 3 similar works changed for 10 of 521. The 4 checks, the Atlas test and all 10 browser tests exit 0.

### A trial of producing candidate pairs for checking closeness by machine

The author's question: "Is it possible for an agent to do checks like we have been doing, that these two should be close, or that it is odd for these two to be close?". The surveyor answered that judging one pair (dividing the distance by category, and sorting the differences into rule differences, inconsistent records, omissions and properties of the computation) can be done by an agent, but discovering which pairs to examine needs clues not used in the distance, and proposed a trial of reading about the top 20 pairs from 3 clues that can be produced by machine. The author's decision: "Try it".

**Facts**: with [scripts/audit-pair-candidates.py](../../scripts/audit-pair-candidates.py) (standard library only, writes nothing; the same output in 2 runs), the following candidates were produced from per-game distances (the closest pair of variants).
- Titles: pairs sharing a rare word in the title (a word appearing in 4 titles or fewer; for 4 or more letters, also looking inside one-word titles) and not within each other's top 10. 372 pairs.
- Tags: pairs sharing a rare Mechanic tags token (8 works or fewer) and not within each other's top 10. 320 pairs.
- Few tokens: pairs within each other's top 3 where 60% or more of the closeness (the sum of weight × (1 − distance)) comes from categories with 2 tokens or fewer across the 2 works. 356 pairs.

**Facts**: 20 pairs in all from the top of each clue were read with the records' summaries and the per-category differences (the original sources were not read).

| Clue | Pair | Reading |
| --- | --- | --- |
| Title | Noiz2 (Java)—Noiz2sa (0.742) | The same series. Input (mouse and arrow keys), automatic locking laser and manual shooting, and the slowing action are rule differences. The same mechanism of destroyed enemies' bullets turning into stars is written as a role change (bullet→collectible) in Noiz2 and as spawning and conversion in Noiz2sa, a candidate inconsistency in the records |
| Title | Noiz (WonderSwan)—Noiz2 (Java), SPIKE SIDE—SPIKE TUBES, CLEAN ROBO—CLEANER, PUMP PRESS—TAPPUMP, ORBIT GRAZER—Orbit Jumper, LeftRedRightBlue—ROW LEFT RIGHT | Only the title words overlap by chance, and the rules differ. Being far apart is reasonable |
| Tag | WIPE BLADE—WIPER (weapon:wipe) | Only the wiping weapon is shared; the rest differs. But WIPE BLADE's press action "makes a wipe attack and reverses the next rotation direction" while its purpose is only attack, so reverse_state is a candidate omission (the same form as PERISCOPE PING's shoot / reverse_state) |
| Tag | RPS—BOMB UP (weapon:blow off) | Only blowing away is shared. RPS's press action (moving to the right lane, cycling the kind of hand) has the purpose reverse_state, which is cycling, not reversing, so it is a candidate mistake |
| Tag | TWO FACED—UD CAVE, BALLS BOMBS—HOPPING P, CLEAN ROBO—SQUARE BAR, COUNTER B—REFLECTOR, D FIGHT—SMOKE G | They share one rare mechanism, but almost all other rules differ. Being far apart is reasonable (with the tag weight 0.5 and 1 token, one shared tag does not make them close) |
| Few tokens | snowdrop—WallAll (0.500), PRESS M—R RING (0.522), HOPPIN HAZARDS—thread (0.402) | Games of moving the ship with the mouse (or holding) to avoid things. The closeness comes from the match of "moving the ship by input" in Input, Actions and Purpose. HOPPIN HAZARDS and thread also share the ship's size affecting danger and scoring, and their closeness reads as reasonable |
| Few tokens | boxpress—ocwalls (0.625), SPRINGING TREE—FROM FOUR SIDES (0.529) | The side with a thin record (boxpress has empty Interactions, a known open issue; SPRINGING TREE has no original source and is a record of only the author's statements) becomes close by the match of movement alone. Due to the properties of the computation and thin records |
| Few tokens | JUGGLING ACT—TOSSED HUMANS SPLIT OVER (0.765) | The closeness comes from the match of scoring (contact) and termination (ending when all are lost). The subject of bouncing things without dropping them is shared, and their closeness reads as reasonable |

**Facts**: "moving the ship by input" appears in 3 places: Input's `signal>action=…>move`, Actions' `action=move|…`, and Purpose's `purpose=move`. On the same idea as tokens-1.1, an estimate also left out `purpose=<value>` that only restates the classification. 406 tokens disappear, and the 3 similar works change for 296 of 521. The distances of the pairs above widen by about 0.1, but their ranks for each other hardly changed (snowdrop—WallAll 3rd→4th, SPRINGING TREE—FROM FOUR SIDES 1st→1st). It was read as better not to adopt it, as it does not justify the swap across the whole.

**Interpretation (the surveyor's)**:
- The title clue had many chance matches, and the hits were limited to works of a series (the Noiz series). It needs narrowing down to pairs where sharing a rare word reveals series or port relationships.
- With the tag clue, many pairs themselves were reasonably far, "sharing only one mechanism". But while reading, 2 candidate omissions or mistakes of purposes were found. It is useful less for judging pairs than as an occasion to reread the records of works with rare mechanisms.
- The few-tokens clue found works with thin records (boxpress, SPRINGING TREE). Pairs close only by the match of movement are often reasonable as a genre (moving the ship to avoid things).
- Of the 20 pairs, 3 are candidates to fix right away (how Noiz2 and Noiz2sa are written, the purposes of WIPE BLADE and RPS). The rest were reasonable or known thin records. Compared with the 5 pairs the author chose, where all 5 had something to fix, the machine's candidates have few hits.

#### Checking the 3 cases from the trial

At the author's instruction, the 3 cases were checked in the original sources and fixed.

**Facts**:
- In the stored source of Noiz2 (Java) (BulletmlManager.wipeBullets, Ship.addBonusWiped), for each bullet with a parent within the range of the destroyed enemy ((kind+1)×5120, Manhattan distance), a separate Bonus from the pool is produced at its position and speed, and the bullet itself is removed with `x = NOT_EXIST`. The roles of the same individual do not change. The same place in the PocketCosmo version was the same. In both records the role change was removed, the interaction wipe-to-star (when an enemy is destroyed, remove bullets and produce stars) was added, and the conversion was split into 2: bullet→star and star→points. This matches how the Noiz2sa record is written (wipe-to-bonus, 2 conversions).
- In the stored main of WIPE BLADE, pressing attacks (isWiping) and at the same time reverses the rotation direction of the blade with `bladeDir = -bladeDir`, changing the blade's later movement and where the attack's arc reaches. reverse_state was added to the purpose (inferred).
- RPS's purpose reverse_state comes from the author's tag `on pressed:reverse state` (copied, explicit). The tag's description lists "the direction of things, the state of passages, the lane or field passed, polarity", and RPS's press action moves lanes. The candidate mistake was a miss and was not changed.

**Facts (Atlas)**: Noiz2 (Java)—Noiz2sa went from 0.742 to 0.613 (not within each other's top 10; input, the locking mechanism and the slowing action differ). Noiz2—Noiz (Java) went from 0.591 to 0.540. WIPE BLADE's 3 close works went from ATTT, timber-test and EARTH DEFENSE STICKS to WIPER (0.672), THRUST STRAFE and EARTH DEFENSE STICKS. The 3 similar works changed for 7 of 521.

**Open (the surveyor's reading)**: in the same 2 works, the class of the points per star (bonus-value) is `multiplier` in Noiz2 and `score` in Noiz2sa, and lives are `health` in Noiz2 and `inventory` in Noiz2sa. Across all records too, states that look like lives split into `inventory` 25 and `health` 18, and states that look like points per star or enemy into `score` 21 and `multiplier` 4. Aligning only the 2 works would put them out of step with other records, so they were not fixed. Which to align to is a vocabulary decision, left to the author.
