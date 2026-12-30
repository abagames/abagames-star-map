# Design of the star map of works

A static web prototype with an English UI. Not a settled page of the KB itself, but a record of design decisions and implementation.

## Experience

Look over the body of works, go into a category, pick a work of interest, and go on to where it is published. Exploring can start without knowing any titles. One map connects the whole view and the individual images.

## References and decisions

- [An introduction and review of Radio Garden](https://www.dutchdesignawards.nl/en/gallery/radio-garden/): the map is the main surface for interaction, with few controls. Here the permanent sidebar is dropped.
- [Musicmap](https://musicmap.info/): categories and details unfold with zoom. Here categories show in the whole view and titles when close.
- [t-SNE Map](https://artsandculture.google.com/experiment/t-sne-map/7wH9ip7DnTX-bA?hl=en): a space for exploring a set of images. Here image similarity is not computed; the categories of the source CSV are used.
- [Generous Interfaces](https://mtchl.net/generous-interfaces-for-digital-cultural-collections/): show the collection before asking for a search term. The map is shown from the first screen.

These are design decisions informed by the public descriptions; they are not a record of evaluating each service as a user.

## Comparison

A dark space with glowing points makes it hard to see differences between works in the whole view. An image grid is easy to read, but the breadth of the collection fits into an ordinary list. The first version used a pale, plate-like image map, but the author pointed out that it did not look like a star map. The current version places star clusters on a deep ink background, switching to the work images when close. Search and the list remain as alternative routes to the same data.

Background #10171E, text #D9E1E4, selection #E5B97F. In the distance, stars in the characteristic color extracted from each work's image. Close up, images keep their aspect ratio. The rules around category labels are removed. Every star corresponds to a catalog item; no decorative stars or unfounded connecting lines are added. A faint glow is applied only to stars. Differences in star size are decoration for telling stars apart, and do not represent popularity or importance. Star colors come from the images, and do not represent category, era or how fun a work is.

## Layout

The source CSV has 17 categories. One Button 245, Flash 114 and Browser 92 make up 451 entries. This imbalance is shown by the size of the clusters. The three large categories are placed at the top and center, the small ones around them. With a fixed seed, an elliptical star cluster is generated per category, with density drawn towards the center. Stars keep at least 47 world units apart. Positions do not change on reload. Distance and size are not to be read as popularity, era or influence. Small categories get margins not proportional to their counts, to make room for labels.

In the distance, works show as stars. Between zoom 1.05 and 1.85 the work images fade in, and fetching images starts at that point. Those that cannot be fetched show a short title. At zoom 2.1 and above, work names show. In the whole view on smartphones, the large categories are shown to avoid overlapping annotations, and small category names show on zooming in. The full names of works can be read in the details, search and list.

## Interaction and state

A category button fits the view to that range. Selecting a search result moves to the work. While search or the play-destination filter is active, coordinates do not change and the rest is dimmed. The list shares the same filtered result. Details open only on selection, and closing them keeps the camera. The work ID is kept in the URL fragment, so the same work can be reached directly. The whole-view button does not clear the search conditions.

On mobile everything can be reached from the category buttons and the list, even without pinching. Details are at the bottom. Tap targets are at least 44px. There are no hover-only interactions. Instead of tabbing through every work on the map itself, a DOM list of the same works is provided.

## Evidence and data

The input is the 513 rows of ../sources/abagames_games.csv (2026-08-15). The source data's URLs, categories and titles are kept. Publication years are not estimated. The 333 play destinations and 180 introduction destinations are the source CSV's classification. The 5 entries without a destination are kept. Only a few links to confirmed individual KB pages are added by hand.

Images are fetched externally. Guarantees that works run, coverage of all periods, and rankings of fun are not shown. Supplementary works and external artefacts are not added unconditionally to the 513 entries of the source CSV.

## Open questions from the prototype

- Whether the sizes of clusters and categories come across in the whole view, and whether small categories get buried on small screens.
- Whether the density towards the center and the distances between categories help exploration.
- Visibility of large and small images, density of titles, height of the details panel.
- Comparing the current instant camera movement with a 200–300ms interpolation. The first version moves instantly.
- Where focus returns to, operation on real smartphones, exploration tests with users.
- How to let readers read KB records as HTML in the public version, and the caching policy for images.

Visual optimality and feel are unsettled. Mechanical checks of operation and human evaluation of exploration are kept distinct.

## Star colors: matching the work images

Implements "the colors of the work screen", chosen by the author. At build time the image is fetched, and the first frame is reduced to 64×64 in the browser and analyzed. Transparent pixels, lightness under 0.10 or over 0.92, and saturation under 0.20 are excluded. Pixels are sorted into 24 hue bins, and the RGB average of the bin with the most weight (weighted by saturation squared) is the representative color. To be distinguishable on a dark background, the display color's saturation is adjusted to 48–90% and lightness to 59–73%; the original RGB is kept too. This approximates the characteristic color of the image; it is not a measurement of temperature or of what play is like.

If fewer than 8 pixels qualify, white; if there is no valid image, grey. The on-screen legend and the color swatch in the details explain the meaning. Stars keep their color while selected; selection is shown by a gold outline. In the distance only the color JSON is read, and external images are fetched on zooming in. Analyzing external images directly in the browser is avoided, so that colors in the whole view do not depend on CORS or network waits.

`docs/data/colors.json` holds the catalog hash, the original image URLs, the fetched image hashes, the extraction results and the reasons for missing values. GitHub raw links are resolved to the equivalent raw.githubusercontent.com, and trailing spaces in URLs are removed only when fetching. The original URLs are kept. Images are their content at fetch time, with no guarantee that they are the same as at the catalog snapshot. Image files are kept only in a temporary cache and not copied into the outputs. See the README for how to generate. Color changes across whole animations are out of scope.

## Keyboard

`+` / `=`: zoom in, `-`: zoom out, arrows: move the map, Shift + arrows: move further, `0` / Home: whole view, `/` / `F`: search, `L`: switch between map and list, `?`: help, Escape: close search or details. Map shortcuts do not fire while typing in the search field and the like, during IME composition, or inside the help dialog. Browser shortcuts with Ctrl, Command or Alt are left alone. In the list, zooming and moving the map do not fire.

## Revising the CSV

`scripts/update.py --snapshot YYYY-MM-DD` updates the derived data and colors. The counts and the collection date on screen are not fixed. New categories are placed automatically outside the existing clusters, with category names taken from the source data. Colors of items with the same image URL are reused, and colors of removed items are dropped. Re-analyzing when only the image content has changed requires `--refresh-colors` explicitly. The update does not change the source CSV or the KB text. On format errors or failures the derived JSON is restored, and concurrent runs are prevented.

## Projecting onto the time axis

At the author's request, a chronological view that looks at the star map from the side was added. The existing top-down cluster layout is kept, and the view switches to a separate set of coordinates. With years horizontally and categories vertically, the shift in platforms, the density of works each year and changes in the image palette can be read. The 3 columns within a year are placed for readability and do not indicate month, day or order of making. The height of category bands is fitted to crowding, so the area is not to be read as amount of activity.

Year ranges in the sources are positioned by their start year, and the details keep the range. Years specified by the author, estimated, and of revised editions are also used, with their nature stated in the details. Star color is not repurposed for certainty; the correspondence to each image's representative color is kept. Moving to categories, zooming, search, the list and external links to works use the same controls.

## Continuity when switching projection

The reset to the whole view on switching was removed; coordinates are interpolated relative to the selected star or the star nearest the center of the screen. Zoom stays fixed, and the camera is corrected by the movement of the reference star. Camera movement from input coexists with this correction, and reversing midway starts from the current position. A 720ms smoothstep interpolation keeps the start and end speeds low. The year axis fades with the projection's progress, and the category names move too. With reduced motion set, the switch is instant.

Browser tests check the screen coordinates and zoom of the selected star midway and after completion, restoring the layout on reversing midway, and instant completion with reduced motion.

## Aligning Timeline category names to the mean Y

Category names, which had been at the top edge of their bands, were moved to the arithmetic mean Y of the star centers of all works. Search and filtering do not recompute the mean, keeping the correspondence in world coordinates stable. The display position at the left edge is fixed, and camera movement and zoom are reflected in Y. Height is adjusted only when labels collide on screen, with a thin leader line showing the true height. The existing star map layout and chronological coordinates are not changed.

## Vertical order of categories in both projections

The band order in Timeline, which followed the catalog order, was changed to ascending order of each category's mean Y of the star centers of all works in Star. Equal means are ordered by category identifier. The Star layout itself is unchanged; Timeline inherits the vertical relationship of categories. Search and filtering do not re-sort. The chronological X and readable spacing within a category, label alignment to the mean Y, and switching that keeps the reference star's screen position and zoom are maintained. A browser check confirms that the category order matches in both projections.

## The camera returning from details to exploring

On the first selection of a work, the zoom, camera position, projection, and the star near the center of the screen with its relative screen position are saved. Selecting other works in succession keeps this exploring state. On selection, the view zooms to at least 3× and moves to where the details do not cover it. On closing, the camera values are restored if the projection and screen size are the same; if they changed, the saved star's relative screen position is mapped to the current projection.

Camera movement uses a 520ms smoothstep, interpolating zoom logarithmically and the world coordinates of the camera center linearly. Manual input can interrupt it. A projection change interrupts camera movement in progress and hands over to the interpolation based on the selected star. Selections from the list also move the map, and closing restores the list's original scroll position.

## All category names in the Star whole view

The restriction that hid small categories in Star by zoom was removed, and all 17 category names show in the initial whole view. When labels collide, their display positions are adjusted without changing star coordinates. On narrow screens they are spread into left and right columns to avoid vertical overlap. The conditions for showing small categories in Timeline are kept. All 17 labels showing, fitting on screen and non-overlapping label rectangles are checked on PC, 390px and 320px.

## Star labels right above their clusters

The bottom edge of Star labels was placed about 5px above the center of the topmost star of the cluster, reducing the margin and button height that had made the text look detached. On mobile, placement near the cluster is preferred too, and spreading left and right is used only on screens too narrow to fit all labels nearby. Overlap avoidance weighs vertical movement more than horizontal, making labels less likely to float far away. Where movement is needed, a thin line shows the link to the cluster. Showing all categories and the Timeline mean-Y alignment are kept.

## Category names not overlapping zoomed images

The reference for Star category names is the top of the cluster in the distance, and moves to the top of the screenshot at zooms where images appear. Position adjustment also treats the rectangles of visible work images and work names as obstacles. When there is no safe nearby position, or when overlapping during a projection transition, that category name is hidden for the time being. The layout of all category names when zoomed out is unchanged.

## Collision tests based on label width

Short category names were given a uniform width of 110–180px, so labels moved even when the text did not overlap. The width was changed to the measured width of the category name and count plus a 12px margin (minimum 42px), aligning the displayed width and the collision test. This particularly prevents needless shifts of short names such as iAPPLI. Avoiding zoomed images keeps using the same width.

## Mechanics / Axes views

At the author's instruction, the first version of [the extension plan](notes/history/atlas-plan-and-trials.md#aba-games-atlas-viewer-extension-plan) was added to the existing star map. Star / Timeline are points for the 522 catalog items, and Mechanics / Axes are points for the 522 variants whose main rules were surveyed in stage 1; the sets of points do not replace each other. Distances, neighbors, the projection and Axes values are only read from offline outputs (`docs/data/atlas/`) and are not computed in the browser. The outputs are read when Mechanics / Axes is first opened, and the manifest version and each file's SHA-256 are checked. If they do not match, only the 2 new views stop, with the reason shown.

- **Switching** (movement was later added to switches between sets too; see "Movement when switching across views" below): between views with the same set of points (Star⇄Timeline, Mechanics⇄Axes), interpolation keeps the reference point as before. A switch that changes the set places the counterpart (catalog item⇄variant) of the selected point, or the point near the center of the screen, at the same screen position. Zoom is remembered per view, and a view opened for the first time uses the zoom that fits everything. Works with no counterpart get no position.
- **Selection**: a work with a single variant moves to that variant. A work with several variants offers a choice, without guessing a standard version until one is chosen. The 24 items out of the survey's scope (tools, libraries, writing and the like) show "Not mapped in Mechanics" and their recorded type, with a button to go to Star / Timeline.
- **Details**: first states that the comparison is of the main rules of stage 1 (profile stage1-core-sets-v1). Similar works are up to 3 other works by the original distance, with other variants of the same work in a separate box. Reasons show up to 3 categories with the most shared tokens, up to 3 items each, described as "sharing the skeleton of the rules", without claiming that conditions or amounts match. The distance value is folded away, with a note that it is not a probability. Compare lists the shared and one-sided items by category (all categories are confirmed, so one-sided items are confirmed differences). The structure of the rules is read when the feature file is opened. Records based only on the author's statements say so.
- **Display**: while selected, variants of the same work are joined by thin lines and similar works are marked with dotted rings. Pressing overlapping points opens a list of candidates. The Mechanics notes say that distances on screen are approximate, that empty space is not unexplored, and that clusters are not genres.
- **Axes**: the default is Signal variety × Automation. Points are placed on a grid by value, and points with the same value are arranged in a spiral for display only (not saved; the legend and notes say it is not a difference in value). Selecting a point lists the candidates at the same position in the details. The coordinate scale matches Mechanics, so things look about the same size at the same zoom.
- **Color**: Image / Year / Platform / Input / None, remembered per view (initially Image for Star and Timeline, Year for Mechanics and Axes; changed to be shared by all views, see "Unifying color" below). Year is the start year of the year range across the whole catalog, grey if unknown. Platform is the catalog category in Star / Timeline, and the grouping of the surveyed version's platform in Mechanics / Axes. Input is the classification of signals per variant (Discrete / Continuous / Gesture / Mixed / Automatic only / Unknown). For catalog items, Mixed if the classifications of the corresponding variants differ, and Not compared for items out of the survey's scope.
- **Narrow screens**: below 600px the header buttons get short names (Find / Time / Mech / Axes / List), with the full names kept as labels for screen readers. Mechanics details become one column.
- **Keyboard**: M and X switch views, and the same key returns to Star (changed; see "Choosing the view" below). The list shows the current set of points (522 variants in Mechanics / Axes).

Unsettled: evaluation of exploring on real devices and by users, display density in environments where images can be fetched, readability of the Axes arrangement, how the shapes in Mechanics (arms and small chains from n_neighbors=5) are received.

Items of the plan not implemented in the first version: on mobile, "the first tap shows brief information, Details shows the details" (currently the first tap opens the details as before), a diagram of role changes (currently the structure of the rules is listed in prose), survey coverage tables by era and platform, always showing coverage counts per work (the status shows the variant and game counts; coverage of works shows in search and details), aligning to the old layout on revision (no previous version, as this is the first).

## Mechanics / Axes version 2: groups and reasons for similarity

Added on the basis of the author's decisions on [trial 3](notes/history/atlas-plan-and-trials.md#atlas-trial-3-report-groups-group-names-rule-volume--isolation) (all as proposed). Groups, group names and certainty are read from `docs/data/atlas/clusters.json` (clusters-0.2) and are not computed in the browser. If this file is missing or its version differs, only the group display is omitted.

- **Group areas**: in Mechanics, a group made from the original distances is shaded faintly as a union of circles centered on each member's point. To keep overlapping circles of the same group from getting darker, they are drawn on one layer and then composited. Only stable groups are shaded, in a color per group. Unstable groups are neither shown nor selectable (not in the map shading, selection from areas, the details' "Groups", related groups on cards, the Group color, or direct links; the author's decision). They remain in `clusters.json` in the data.
- **Levels by scale**: relative to the zoom that fits everything, below 1.8× the coarse level (h0.65), below 3.5× the middle (h0.60), and above that the fine level (h0.50) is shown.
- **Opening a group from its area**: for groups whose name is not nearby, hovering over the shading of a stable group (where there are no points) highlights that group and shows "Group: … — click to open" in the status. Pressing opens the group's card. Over a point, a work is selected as before. The shading radius is at least 18px, leaving a pressable rim outside the points' hit area (12px) (in the whole view about 30–40% of the shading is pressable, 50–80% when zoomed; the author's decision).
- **Group names**: placed above the representative work of a stable group. Larger groups take priority, and names are not shown where they overlap or at zooms where screenshots appear. A name is the first 2 tokens that lean towards the group. Input and action are the same fact, so they are treated as one aspect. Picking up items ("The player picks up a collectible", "The player removes a resource" and "A collectible/resource is used up for …"), triggers of scoring (`score_trigger` and `trigger_op=…|score`), and removal of the player by a rule (`interaction=none|destroy|player`) with termination ending in failure are each treated as one aspect as well. Common tokens held by 30% or more of all games are not used in names (to convey differences between groups; all on the generator side, the author's decision). So some groups have names of 1–2 elements. Elements shared by all members can be seen under "Shared by all" on the card.
- **Group cards**: pressing a name shows the following in the details. The image is the representative work's, with a note saying so. The link to the single representative work (Play / Visit page) is not shown, as it could be confused with a link for the group; it opens from the representative work's details. Opening a card moves the camera so that all members fit in the area not hidden by the details panel (left of the right panel on desktop, above the bottom panel on narrow screens). It only stays put when all members are already visible and fitting them would barely zoom in (1.15× or less) (a group with points that are small, even if widely spread, is zoomed). While a card is open, that group's level of areas is drawn regardless of zoom. Closing returns to the original position. On the map, everything other than the group's members is dimmed. `#view=mechanics&group=<id>` opens it directly.
  - Leaning tokens and their proportions inside and outside the group
  - Tokens held by all, and tokens split within the group
  - Certainty (the condition that broke it most)
  - The representative work, and works close to another group with that group
  - Groups at the coarse and fine levels
  - Members
- **Work details**:
  - A contribution bar for each similar work. It shows the weight in each category's comparison (width) and the share that is shared (fill), and "Shared most in" names the top categories in text too.
  - The groups it belongs to at the 3 levels are listed.
- **Lighting up shared points**: for the rule skeletons in the details (reasons for similarity, Compare, the structure of rules, group cards), hover and focus light up all variants with that skeleton and dim the rest. The status shows "N of 522 variants (G games)". A common skeleton lights up the whole map, showing that it is not a reason. Works in both Mechanics and Axes.
- **Neighbor lines**: in Mechanics, lines go from the selected work to its 3 similar works. Thickness reflects the original distance, and lines are drawn even to partners that are far away in 2D.
- **Color**: Group (a color per coarse-level group, grey for none) was added to Mechanics / Axes. In Axes, groups are shown by color only, without overlaying areas or names.
- **Axes**: Rule count and Isolation were added to the choices (the default unchanged; Rule count was later removed in the review of axes, see "Reviewing the axes" below). Axes with many kinds of values get ticks at round numbers instead of one per value. As notes on the axes in use, it is stated that the amount of rules depends on how fine-grained the record is, and that isolation is relative among surveyed works and not Novelty.
- **Excluding processing due to implementation constraints**: in 5 jsgame256 works, the effect of resetting the score and frame counter on collision is due to the 256-character constraint and is not a feature of the works (the author's statement). It is removed from the Atlas tokens (feature `tokens-0.4`; the records are unchanged).
- **Excluding processing order**: `sequence` in `timing_dependencies` is the processing order within a frame in the records, so it is excluded from comparison (feature `tokens-0.5`, [the token audit](notes/history/atlas-token-audits.md#atlas-token-audit-unsuitable-and-self-evident-elements), the author's decision).
- **Works outside the catalog**: the 11 works surveyed as supplementary candidates in stage 1 (zyoukuu, rowcov, 3 works of crisp-game-lib-12-games, 2 works of rewinders, 業平 / Narihira, 2 works of solitaire-forge, sample-deep-diver) have no catalog row and no images or links. To avoid confusion with load failures they show "Not in the catalog — surveyed from its source. No image or play link is recorded.", and the first URL of the sources read in the survey is shown as "Source ↗" (`source_urls` in `variants.json`, generator 0.3.1). They are not excluded from computation (the author's decision).
- **Wording**: tokens are shown as short English sentences (for example `signal>action=hold>move` as "Hold to move", `interaction=player|score|state:score` as "The player scores", `termination=run|failure|collision` as "The run ends on collision (failure)"). In one-line places (group names on the map, card headings, the status) they are separated by " / ", and in the details panel they are a bulleted list, one item per line (the author's decision). The old separator "·" was hard to tell from the "→" inside elements. The player removing a collectible is written "The player picks up a collectible" (the records' vocabulary has no pick-up effect, and pick-ups are recorded as removal). About 85% of resource removals are pick-ups, but there are exceptions, so it is written "The player removes a resource (mostly pickups)". Tokens made from another role of the player's entity (target and the like) get "(the player)" (in a work's details judged by that work's record, for groups by more than half of the holding works). State variables of kind time (remaining power-up time, waiting time, frame counters and the like) are written "a timer", distinguished from manipulating the flow of time ("Time can slow down" and the like, `time_manipulation`). The former "The player changes the time" made the rule of jsgame 256 works (lineart, piyopoyon and others), "reset the score and frame counter on collision", look like time manipulation. Score `timeout` is shown as "Scores over time or distance (timeout)", and effect `timeout` as "A timer (timeout) causes …", because many of the surveyed records were periodic scoring or processing (checking the vocabulary is a candidate in the BACKLOG).

Unsettled: how users read group names and areas, and the number of group colors (37 colors repeat). The way names are chosen still has the duplication where scoring (`score_trigger`) and effects (`trigger_op=…|score`) state the same fact in different categories, and elements whose meaning is hard to convey, such as "Collision has no direct effect" ("Reflecting the decisions" in the trial 3 report).

## Conflict between keyboard and mouse in the list

The cause of `tests/hover-status.cjs` failing now and then was investigated.

- **What happened**: focusing a work with the keyboard while the mouse cursor rested over the list scrolled the list. When another work came under the resting cursor, the browser sent that work a pointerenter (and the previous work a pointerleave). So the status was rewritten to the work under the cursor (or the default text), not the focused work.
- **Effect**: the status is read aloud (aria-live), so keyboard and screen reader users were told the name of a different work. In the test, it failed now and then depending on where the previous click left the cursor and how that overlapped the scroll position.
- **Fix**: while the list has focus, pointerenter/pointerleave whose cursor coordinates are the same as where the cursor last actually moved (that is, an element only came under it by scrolling) are ignored. When the cursor actually moves over an item, that item is shown.
- **Test**: a step was added that focuses a distant work with the keyboard while the cursor rests at the top of the list. It failed every time on the code before the fix, and passed 10 times in a row after.

## Choosing the view: 4 equal buttons and Categories

At the author's instruction, switching views was changed to 4 buttons in the header: **Categories | Timeline | Mechanics | Axes**.

- **The earlier problem**: the Timeline button swapped its label to "Star map" on every press, mixing the current view and the result of pressing in the same button. Mechanics and Axes returned to Star on a second press, but there was no button to go back to Star itself.
- **Showing the selection**: the 4 are one group (role=group), and only the selected one has `aria-pressed=true`, shown by an underline. Pressing the selected button again does nothing.
- **Names**: Star was renamed **Categories**, after its arrangement (clusters by catalog category), matching the other 3, which name arrangements. The star-like look is common to all views, so "Star Map" remains the name of the whole app.
  - Catalog would not distinguish it, as Timeline arranges the same catalog. Platforms does not fit because it includes ONE BUTTON and MISC. Groups could be confused with the groups in Mechanics.
  - "Show in Star" in the details became "Show in Categories". Internal names (`#view=`, `star` in `window.starMap.view`) are unchanged.
- **Keyboard**: C, T, M and X go to each view. Returning to Categories with the same key was removed.
- **Narrow screens**: below 600px abbreviations are used (Cat / Time / Mech / Axes). Even at 320px, Find, the 4 views, List and ? fit on screen (checked in `tests/mechanics.cjs`).

## Unifying color

By the author's decision, the Color choice is shared by all views (initially Image).

- **Reason**: color marks a work, and if the same work has the same color when the view changes, its position can be followed in another view. Remembering it per view changes the color of every point on each switch, breaking the marks and making the chosen color seem to vanish.
- **Group**: selectable in all views.
  - Catalog items are colored with the stable coarse-level group of the corresponding variant. When there are several variants in different groups (including when one has no group), pale grey "variants in different groups"; with no corresponding group, grey.
  - Choosing Group in Categories / Timeline loads the Mechanics data on the spot. If it cannot load, the choice is reverted.
- **Year legend**: year colors change continuously, so instead of 3 swatches they are shown as a color band from the first year to the last (with the years at both ends). Unknown (grey) is a separate swatch apart from the band.
- **Colors whose meaning changes by view**: Platform is the catalog category in Categories / Timeline, and the surveyed version's runtime environment in Mechanics / Axes. The legend heading tells them apart.

## Movement when switching across views

At the author's instruction, movement of points was added to switches between Categories / Timeline and Mechanics / Axes as well. Before, one reference point was placed at the same screen position and the display was swapped all at once.

- **Correspondence**: follows the correspondence between catalog items and surveyed variants (`catalog_coverage`).
  - The 492 one-to-one items move to their new positions.
  - The 6 items with several variants (20 variants) split from one point. In the other direction they merge.
  - The 24 items out of the survey's scope fade out in place, and the 11 works outside the catalog appear in place.
- **Coordinates**: the 2 views differ in coordinate units and zoom, so interpolation is in screen coordinates, from the position under the camera before the switch to the position under the camera after. The arrival position is computed every frame, so panning during the move does not throw it off. The reference point (the selected work or the point nearest the center of the screen) does not move.
- **Time**: 820ms. Points further from the reference point start moving up to 220ms later, to make them easier to follow.
- **Color**: the kind of color is shared by all views, but values can differ between catalog items and variants, as with Platform, so colors are blended along the movement.
- **Display**: during the move, category names, group areas and names, and images are not shown; only points are drawn.
- **Interruption**: choosing another view during the move stops the movement and starts the new switch.
- **Reduced motion**: if set, the switch is instant as before.
- **Checks**: `tests/mechanics.cjs` confirms that the counts moving, splitting, disappearing and appearing match the data's correspondence, plus interruption and reduced motion. In headless Chromium at 1440×1000, the frame interval during movement was 16.8ms at p95.

## Reviewing the axes

At the author's request, the Axes axes were checked for dependence on how fine-grained the records are (Spearman correlation with the number of record rows), overlap between axes, and spread of values. The author accepted the proposal. The axes became these 5.

| Axis | Treatment | Basis |
| --- | --- | --- |
| Signal variety | Kept | Correlation with row count 0.31. Few values (1–5) but a clear meaning. Correlation with Automation −0.34 |
| Automation | Kept | Correlation with row count 0.19. Correlation with year 0.48; newer works have a higher automatic share |
| Role swaps | Replaced Role transformation types | Counts only changes where a role is both lost and gained. Correlation with row count fell from 0.33 to 0.09. HEAD RUSH went from 8 to 3. 453 works have 0, so it is nearly "whether roles swap" |
| Year | Added | The catalog item's first year (the first year of a range, the earliest of several, estimates included). Not the year of the surveyed version. No value for the 11 works outside the catalog |
| Isolation | Kept | Correlation with row count 0.02 |

- **Rule count removed**: its correlation with the number of record rows was 0.84; it measured the amount of record rather than the amount of rules.
- **Candidates not added**:
  - The relation between score and survival: only 1 work has a value in the records.
  - Strictness of input timing: only 101 works apply, mostly 0.
  - Counts of resource conversions and interactions: correlations with the record row count of 0.54 and 0.67.
  - Kinds of ending: not numeric, so suited to color rather than an axis.
- **Default**: still Signal variety × Automation.
- **Notes**: every axis gets a one-line description (the author's decision). Below the Axes chart the descriptions of the 2 chosen axes are shown, and in the details below each axis's value.
- **Generation**: generator 0.6.0 (`AXES` in `build-atlas.py`). Isolation is in `EXTRA_AXES` of `build-atlas-clusters.py`, and the manifest's `extra_axes` keeps the correlations with the record row count, year and so on.


## Removing MAZTIC's automatic solution from the set of points

At the author's pointing out, the record of MAZTIC's URL `a` (replaying the input sequence from generation = the solution; the player does not operate) was removed from the variants ([MAZTIC](games/mechanics/maztic/README.md)). The points of Mechanics / Axes became 522 variants (509 games). After rebuilding, the composition of groups is unchanged apart from this variant leaving. The coarse-level group containing MAZTIC was renumbered from h0.65-21 to h0.65-28, and the "action" element of its name was replaced by the "input" element of the same aspect. Group numbers are assigned in sort order, so h0.65-22 to 28 also moved up by one. The figures in the reports of trials 1–3 and the audits stay as of their time.

## Wording of time difficulty changes and the target role

The author's decision ([the audit addendum](notes/history/atlas-token-audits.md#atlas-token-audit-unsuitable-and-self-evident-elements)). Difficulty changes of class time are shown as "Waits and durations get shorter / longer over play" (most targets are spawn intervals, not timers). With feature `tokens-0.6`, no tokens are made from the `target` role of entities that also hold other roles. After rebuilding, the groups are 33 at the fine level (26 stable), 43 middle (10) and 40 coarse (15). Group numbers changed.

## Simplifying the details

At the author's instruction, links to the survey record (JSON) and the record page (README) were removed from the Mechanics / Axes details. The "(stage-1 features)" annotation on the "Rule structure" heading was removed too.

## Wording of resource conversion

The author's decision. Resource conversions whose input disappears (`consumed=true`) are shown as "A collectible is used up for score", and those whose input remains (`consumed=false`) as "The player earns score and stays". Those without a record stay "… turns into …". The former "turns into … (used up)" read as disappearing even where there was no annotation.

The 2 notes "Compared on the main rules confirmed in stage 1 …" in the details and "Nearest by the original feature distance … Point at a shared item …" above the similar works were also removed (the author's instruction).

Every on-screen "stage-1" was removed (the legend, Axes notes, group card notes; the author's instruction). The profile name `stage1-core-sets-v1` used for version checks and the axis definition texts in the outputs (not shown on screen) remain.

## Year annotations

At the author's instruction, the long annotation after the year in the details (for example "(inferred) Provisional placement year; original release year unconfirmed.") was removed. The short kinds (Provisional year, Estimated release, Revised edition, Release) remain, so that estimated years do not look settled.

## Wording of changes that only lose the target role

The author's decision. Role changes that only lose the target role and gain no new role (`transition=-{target}+{}`; 29 cases in 19 works) are shown as "Can no longer be hit or scored (target spent)". Examples are bars already scored (CATAPULT), used islands (ECHO BRIDGE) and crushed people (DOSHIN). The former "Stops being a target" did not convey what happens. As with A7Xpg's ship while invincible, target is also given to the side that takes enemy attacks, so "hit" was included. Those that lose other roles too ("Stops being a hazard/target" and the like) keep their wording.

## Removing level names from the groups in the details

The author's decision. "Groups" in the details no longer has a row per level (Fine / Middle / Coarse); it lists only the stable groups the work is in, smallest first, with "N games". A group that appears at a higher level with the same members is merged into one (of the 259 variants in some group, 193 are effectively in 1 group and 66 in 2 nested groups). If it is in no group, a single line "Not in a group" is written, without separating the reasons (not enough close works / the group is unstable and hidden). On group cards too, the level name in the heading and "cut at distance …" were removed, and "Other levels (Coarser/Finer)" became "Larger and smaller groups (Larger/Smaller)" (levels with the same members are skipped). Levels are used only for switching by zoom on the map and for the Group color (Coarse), which are unchanged.

## Wording of movement by rules

The author's decision. Movement without an actor (`interaction=none|move|state:position`; 143 variants) was changed from "The game moves things" to "Things move on their own (enemies, walls, balls, …)". Of the 279 cases in the original records, 251 are triggered by the passage of time (every frame): enemies, obstacles, walls, bullets, balls and so on moving by themselves. The token's target is only the kind of state, position, and the token does not say what moves, so the examples are those common in the records. Movement with an actor ("The player moves things" and the like) keeps its wording.

## Subjects of interactions without an actor

The author's decision. Of the interactions without an actor (changes by the game's rules), 3 groups that read wrongly with "The game" as the subject were changed.
- Scoring (`interaction=none|score|state:score`; 92 variants): "The game scores" reads as if the opponent scores, so it is "Score is added by a rule (over time, on clearing, …)". The content is distance points every frame, meeting quotas, matching target values, enemy bullets hitting enemies, and so on.
- Removal (`interaction=none|destroy|…`, other than player): "The game destroys a hazard" reads as destroying, but the 315 cases in the records are mostly state thresholds 174, passage of time 114, collisions 21 and so on, centring on vanishing off screen, on timing out or at length 0. It is "A hazard is removed by a rule (off screen, timed out, …)", matching the form of the earlier "The player is removed by a rule (…)".
- No effect (`interaction=none|-|…`): "The game meets a terrain" makes no sense, so it is "A rule involves a terrain (no direct effect)", and where there is no target either, "A rule with no direct effect".

"The game spawns/changes/moves …" reads naturally as "the rules spawn, change, move", so it stays. Awkward one-off wordings (damages the health and the like) and the article in "a terrain" are unchanged.

## Removing the Axes view

After an analysis answering the author's question (does Axes help to survey the works, is Mechanics alone enough?), the author took option (a). The Axes view was removed, and its measures moved to color, a split of Input, and sorting of the list.

The analysis (521 variants, aggregated from the outputs in `docs/data/atlas/`; not a human evaluation of exploration):

- **Concentration of values**: Signal variety is 1 or 2 for 89%, and Role swaps is 0 for 87%. On the default 2 axes (Signal variety × Automation), 521 points overlapped at 26 places (at most 128 points).
- **Granularity of Automation**: it is a ratio over 1–4 functional actions, and 140 points are "1 of 2 automatic". Its value depends on how the record splits things more than on the rules.
- **Correspondence with Mechanics**: the Spearman correlations between differences in axis values and the original distance are Signal variety 0.09, Automation 0.11, Role swaps 0.21, Isolation 0.18, Year 0.33. The share of pairs with distance under 0.6 at the same position on the default 2 axes is 28%, not much different from 15% for random pairs. The coarse-level groups were scattered across the axes (the group of 82 works at 10 places).
- **Coherence as color**: the difference between the share of the 5 nearest points in the Mechanics layout with the same value and the share of random pairs with the same value is Automation +0.17, Signal variety +0.15, Isolation +0.11, Role swaps +0.06.
- **Signal variety and Input**: Mixed is all Signal variety 2 or more, Continuous nearly all 1. The only new information is within Discrete: 196 with 1, 182 with 2 or more.

Decisions and implementation:

- **Axes view**: removed. The header button, the `X` key, the axis choice and the list of candidates at the same position are gone. Old `#view=axes` links open Mechanics.
- **Color**: Automation and Isolation were added to Color. They are shown with the same band legend as Year, with hues from purple (low) to yellow-green (high) to tell them from years. The ends are labelled "all by input" / "all automatic" for Automation and "close" / "isolated" for Isolation. The legend gets a one-line description of the measure. Catalog items take the value if the corresponding variants agree, "variants differ" if they differ, and "not compared" if there is no counterpart. Choosing them in Categories / Timeline loads the Mechanics data on the spot.
- **Signal variety**: not a color of its own. Input's Discrete is split into "Discrete, one kind" and "Discrete, several kinds" (split in the viewer; `input_family` in `variants.json` is unchanged). One-button works with press + hold also become "several kinds", so it is not the number of buttons. The legend adds "kinds: press, hold, point, …".
- **Role swaps**: not a color. It remains as a sort of the Mechanics list.
- **Sorting the list**: a Sort in the footer of the Mechanics list orders by any of the 5 measures, highest first (unknown last, ties by title), showing the value on each item. Default returns to the original order. Map positions do not change.
- **Details**: the heading "Axes" became "Measures". The values of the 5 measures and their one-line descriptions remain.
- **Outputs**: unchanged. `axes` in `layouts.json` (values, basis, reasons for null) is read by color, sorting and details.

Unsettled: whether differences in value can be read from the color band, and whether sorting the list is used in exploring, have not been evaluated by people.

## Merging the list into the Search field

On the author's question (should List be a tab equal to Categories, Timeline and Mechanics, or could it be removed altogether?), the following was considered.

- **Why not a tab**: List was not an arrangement but a way of showing the current view's set of points (in Categories / Timeline the 527 catalog entries in the same order, in Mechanics the 521 surveyed variants and Sort). As a tab, List would need its own choice of whether to list catalog entries or variants.
- **Problems with the switch at the time**: the button label swapped between List and Map (the same problem fixed earlier for Timeline), and pressing a view in the middle of the list returned to the map without telling.
- **Roles that cannot be dropped**: the only route by keyboard to all works (the map is a canvas), a route that shows the collection without knowing titles, a place for results beyond 60 search hits, and sorting by measures.

The author took the plan to merge List's roles into the Search field.

- **Contents of the field**: with an empty search term, it lists all works of the current view (the 60-entry limit was removed). In Mechanics, after the surveyed variants come the catalog items out of the survey's scope, as "not in Mechanics". Counts are shown separately, as in "521 variants · 24 entries not in Mechanics".
- **Sort**: moved from the footer into the field. Shown only in Mechanics; when sorted, the count line adds "by …, highest first" and each row shows its value.
- **Following the view**: switching views with the field open replaces the list with that view's works.
- **Where you return**: choosing a work from the list closes the field and opens the details, and closing the details returns to the field, its scroll position and the chosen row. The same holds when choosing one item from a search term.
- **Hover and keyboard**: the conventions of the former list moved to the field's rows. Focus and hover show the work in the status, and a row that came under a resting cursor by scrolling does not rewrite the status ([Conflict between keyboard and mouse in the list](#conflict-between-keyboard-and-mouse-in-the-list)).
- **Removed**: the Map / List button, the `L` key, and the display of images in a grid. Images can be seen by zooming the map. Whether this replaces the grid has not been evaluated by people.
- **Button name**: the header button stays "Search" ("Find" on narrow screens). The description (title, Help) was worded to say that it also serves as the list.

## Removing the Group color

By the author's decision, Group was removed from Color.

- **Its meaning at the time**: points were colored by the stable groups (groups where more than half the members remain under ±0.025 of the cut height and ±20% of each aspect's weight) of the coarse level (height 0.65). Catalog items took the color of the corresponding variant's group, "variants in different groups" if the groups differed, and grey if there was none.
- **Why it was removed**: there are 14 stable groups, covering 143 variants (27% of 521). One group has 82 works, and the other 13 have 3–9 works. As a color, about 73% would be grey, which does not help to divide the whole by color. The legend's "colors repeat" was written when there were 37 groups, and no longer applied with 14.
- **Kept**: the groups themselves. The shading and names on the Mechanics map (switching levels by scale), group cards, the details' "Groups" and direct `#group=` links are unchanged. The colors of group areas (`groupColor`) are unchanged too.
- **Effect**: the colors that load Mechanics data from Categories / Timeline are now only Automation and Isolation. The processing that gave catalog items a group color was removed.

## Removing the None color

By the author's decision, None was removed from Color. Color now has 6: Image / Year / Platform / Input / Automation / Isolation.

- **Its meaning at the time**: all points painted the same neutral color (`#9fb1bd`), with the legend "No color". Apart from "None is a common neutral color" in the extension plan, there was no record of when it was used.
- **Why it was removed**: information shown on top does not rely on point color. Search filtering and highlighting rule skeletons dim the points not involved (opacity 0.12); highlighting is a green ring, selection a gold ring, and similar works dotted rings and lines. The neutral color helps a little only when reading Mechanics group shading, and shading is an area larger than the points, so it can be read with Image colors too.
- **Migration**: the color choice is not saved, so nothing is needed. The default stays Image.

## Color frames on images

The author's decision. Before, when zooming in turned points into work images, the image background and the image covered the point, and the chosen color (Year, Input and so on) vanished from the map. The legend stayed, so the visible map and the legend disagreed.

- **Frame**: for colors other than Image, a 1px square frame in the work's color is drawn around the image (2px at first, made 1px by the author's decision that it was too assertive). It appears at the same zooms as images (1.05–1.85). The same applies when a title stands in for an image that could not be fetched.
- **Image**: no frame. The color is the characteristic color taken from the image, so a frame would repeat the image.
- **Telling it from other marks**: selection (gold), similar works (blue dotted) and highlighting of rule skeletons (green) are shown by circles outside the image. The color frame is a square along the image's edge, so they can be told apart by shape. It may come close to the blue and green of year colors, but the shapes differ.
- **Checks**: the tests confirm that frame pixels change between Input and Year, and that Image has no frame. On screenshots in an environment with external images blocked (titles standing in), the frame color and its distinction from rings were confirmed. How it looks over real images is unconfirmed.

## Groups without names

Reclassifying records (distance in vocabulary 0.5 and others) produced, for the first time, a stable group with no token leaning towards it (68 works at the coarse level). Names are made from leaning tokens, so this group has no name. No name is shown on the map (it can be opened from its area), and cards and lists show "A group with no distinctive rules".

## Common tokens

Tokens held by 40% or more of variants are not used as grounds for similarity (the author's decision). Where the opposite side has meaning, they become "there is no …" tokens; where the minority value is already a token, the majority value is dropped; otherwise they are dropped. Those split roughly half and half with no clear opposite side are kept. With fewer common tokens, distances widen overall, so the group heights and `close_limit` are set from the distribution so that about as many works enter groups and neighbors as before the change. Details are in the following sections of the [README](README.md).

## Copying a link to the view

"Copy link" in the footer (and the `L` key) copies a URL that reopens what is on screen. It sits with Color and zoom because it is about the current state of the map; the header has no room on narrow screens. Narrow screens show the icon only.

- **Contents**: `view` always; `color`, `q` (search term) and `play=1` only when they differ from the initial state. An open detail is written as `work`, `variant` or `group`. With no detail open, `at=center x,center y,scale` is added unless the map is at "All".
- **ID before position**: regenerating the Atlas moves the works in Mechanics, so a position is not written when there is an ID. A link with only a position can point elsewhere after a regeneration, and the range visible depends on the screen size.
- **Not included**: an open comparison, the list's sort and whether the Find panel is open.
- **Address bar**: not updated by panning, zooming or switching views. The link is made when the button is pressed.
- **Opening**: earlier links (`#work=`, `#view=axes` and others) still work. A link pasted into a tab that already shows the map is applied too.
- **Feedback**: the button shows "Copied" for 1.5 seconds and it is announced. Where the clipboard cannot be used, a field with the link selected is shown for copying by hand.
