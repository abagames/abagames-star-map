#!/usr/bin/env python3
"""Atlas trial 3: groups on the original distances, their distinctive tokens, and the isolation axis
(rule_count was removed by the author on 2026-10-23: it tracked record size).

Python standard library only. Run after build-atlas.py and build-atlas-layout.py:

  python3 scripts/build-atlas-clusters.py

Reads docs/data/atlas/{manifest,variants,features,distances,neighbors,layouts}.json; writes clusters.json,
adds the trial axes to layouts.json and records the evaluation in manifest.json (written last).
Groups are never computed from 2D coordinates; the 2D layout is read only to measure how far the
groups hold together on screen. The specification is docs/atlas-spec.md
(original plan: docs/history/atlas-plan-and-trials.md, 試行3).
"""
import argparse
import collections
import hashlib
import importlib.util
import json
import statistics
from pathlib import Path

project = Path(__file__).resolve().parents[1]


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, project / 'scripts' / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


atlas = load('build_atlas', 'build-atlas.py')
spearman = load('analyze_atlas', 'analyze-atlas.py').spearman

CLUSTERS_VERSION = 'clusters-0.6'
LINKAGE = 'average'
# Cut heights on the original distance, fine to coarse. Re-chosen 2026-11-06 (author: fit the new distribution) after
# tokens-0.9 widened all distances, so each level groups about as many variants as 0.5/0.6/0.65 did before.
LEVELS = [0.64, 0.73, 0.76]
MIN_GAMES = 3                   # a group needs at least this many distinct games
HEIGHT_SHIFT = 0.025            # stability: cut this much lower and higher
WEIGHT_SHIFT = 0.2              # stability: each category weight ±20%
STABLE_JACCARD = 0.5            # stable if the best match keeps at least this overlap in every run
NAME_MIN_SHARE = 0.6            # a name token is held by at least this share of the group's games
NAME_MAX_OVERALL = 0.3          # common tokens (this share of all games or more) never name a group (author, 2026-10-23)
NAME_TOKENS = 3
# Input mappings and Actions state the same fact twice; for names they are one aspect (author, 2026-10-23).
ASPECT = {'Actions': 'Input'}
# Picking up an item is recorded twice: the player removes the collectible (Interactions) and the collectible turns
# into something (Resource conversion). For names they are one aspect too (author, 2026-10-23).
PICKUP = 'pickup'


# The cause of scoring is recorded twice as well: "Scores by collecting" (Scoring) and "Collecting causes scoring"
# (Interactions trigger_op=…|score); one aspect for names (author, 2026-10-23).
SCORE_CAUSE = 'score-cause'
# A rule removing the player (Interactions none|destroy|player: falling out, leaving the area, being boxed in) is
# recorded beside a failure termination in every one of its 24 games; for names the removal and any failure
# termination are one aspect (author, 2026-10-23).
PLAYER_LOSS = 'player-loss'


def aspects(row):
    found = {ASPECT.get(row['category'], row['category'])}
    token = row['token']
    picked = ('collectible', 'resource')
    if token in ('interaction=player|destroy|collectible', 'interaction=player|destroy|resource') or (
            token.startswith('conversion={') and
            set(picked) & set(token.split('{', 1)[1].split('}', 1)[0].split('+'))):
        found.add(PICKUP)
    if token.startswith('score_trigger=') or (token.startswith('trigger_op=') and token.endswith('|score')):
        found.add(SCORE_CAUSE)
    if token == 'interaction=none|destroy|player' or (
            token.startswith('termination=') and token.split('|')[1:2] == ['failure']):
        found.add(PLAYER_LOSS)
    return found
SPLIT_RANGE = (0.3, 0.7)        # tokens held by this share of the group's games are "split"
ISOLATION_K = 3
EXTRA_AXES = {
    'isolation': {
        'label': 'Isolation',
        'definition': 'Mean original distance to the 3 nearest other games (best variant per game, as in '
                      'Nearest). Relative to the surveyed variants only: the many similar browser games lower '
                      'it (Spearman with year -0.27 in trial 3). Not Novelty (no time order) and not worldwide '
                      'novelty. Null if fewer than 3 other games are comparable.',
        'source': 'distances.json via the Nearest ranking',
    },
}


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def average_linkage(matrix):
    """UPGMA by the nearest-neighbour chain. Returns merges (height, a, b, size); leaves are 0..n-1 and
    merge i creates node n+i. Ties go to the lower index, so the result is deterministic."""
    n = len(matrix)
    d = [row[:] for row in matrix]
    size, active, node = [1] * n, [True] * n, list(range(n))
    merges, chain = [], []
    for _ in range(n - 1):
        if not chain:
            chain = [active.index(True)]
        while True:
            a = chain[-1]
            best = min((d[a][k], k) for k in range(n) if k != a and active[k])
            if len(chain) > 1 and d[a][chain[-2]] <= best[0]:
                break
            chain.append(best[1])
        a, b = chain.pop(), chain.pop()
        if a > b:
            a, b = b, a
        merges.append((d[a][b], node[a], node[b], size[a] + size[b]))
        for k in range(n):
            if active[k] and k not in (a, b):
                d[a][k] = d[k][a] = (size[a] * d[a][k] + size[b] * d[b][k]) / (size[a] + size[b])
        active[b] = False
        size[a] += size[b]
        node[a] = n + len(merges) - 1
    return merges


def cut(merges, n, height):
    """Groups (lists of leaf indices) after applying every merge at or below height."""
    parent = list(range(n + len(merges)))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for i, (h, a, b, _) in enumerate(merges):
        if h <= height:
            parent[root(a)] = parent[root(b)] = n + i
    groups = collections.defaultdict(list)
    for i in range(n):
        groups[root(i)].append(i)
    return sorted(groups.values(), key=lambda g: (-len(g), g[0]))


def weighted_matrix(order, tri, weights):
    """Distance matrix from the stored per-category distances under other weights."""
    n = len(order)
    m = [[0.0] * n for _ in range(n)]
    k = 0
    cats = list(tri)
    for i in range(n):
        for j in range(i + 1, n):
            num = den = 0.0
            for c in cats:
                x = tri[c][k]
                if x is not None:
                    num += weights[c] * x
                    den += weights[c]
            m[i][j] = m[j][i] = round(num / den, 6)
            k += 1
    return m


def jaccard(a, b):
    return len(a & b) / len(a | b)


def game_share(members, holders, games):
    """Share of games in members holding a token; a game with several variants counts once, split evenly."""
    per = collections.defaultdict(list)
    for v in members:
        per[games[v]].append(v in holders)
    return sum(sum(x) / len(x) for x in per.values()) / len(per) if per else 0.0


def describe(members, outside, tokens_of, games, player_only=None):
    """Name tokens, common tokens and split tokens of one group, from game-weighted shares."""
    holders = collections.defaultdict(set)
    for v in members | outside:
        for t in tokens_of[v]:
            holders[t].add(v)
    present = {t for v in members for t in tokens_of[v]}
    rows = []
    for t in sorted(present):
        p_in, p_out = game_share(members, holders[t], games), game_share(outside, holders[t], games)
        p_all = game_share(members | outside, holders[t], games)
        in_group = holders[t] & members
        rows.append({'token': t, 'category': category_of[t], 'share_in': round(p_in, 4),
                     'player_entity_share': round(sum(1 for v in in_group if t in (player_only or {}).get(v, ()))
                                                  / len(in_group), 4) if in_group else 0,
                     'share_out': round(p_out, 4), 'share_all': round(p_all, 4), 'variants_in': len(holders[t] & members),
                     'variants_out': len(holders[t] & outside)})
    named, seen = [], set()
    for r in sorted((r for r in rows if r['share_in'] >= NAME_MIN_SHARE and r['share_in'] > r['share_out']
                     and r['share_all'] < NAME_MAX_OVERALL),
                    key=lambda r: (-(r['share_in'] - r['share_out']), -r['share_in'], r['token'])):
        found = aspects(r)
        if not found & seen and len(named) < NAME_TOKENS:  # one per aspect, so a name spans aspects
            named.append(r)
            seen |= found
    common = [r for r in rows if r['share_in'] == 1]
    split = sorted((r for r in rows if SPLIT_RANGE[0] <= r['share_in'] <= SPLIT_RANGE[1]),
                   key=lambda r: (-(r['share_in'] - r['share_out']), r['token']))[:5]
    return named, common, split


def qualifying(groups, game_list):
    """Groups with at least MIN_GAMES distinct games; a group of one game's variants never counts."""
    return [g for g in groups if len({game_list[i] for i in g}) >= MIN_GAMES]


def isolation(order, game_list, matrix, i):
    """Mean distance to the ISOLATION_K nearest other games (Nearest ranking), or None if too few."""
    top, _, _ = atlas.rank_neighbours(order, game_list, matrix, i, ISOLATION_K)
    if len(top) < ISOLATION_K:
        return None, []
    return round(statistics.mean(d for d, _, _ in top), 6), [o for _, _, o in top]


category_of = {}


def main(data):
    manifest = json.loads((data / 'manifest.json').read_text())
    for name, digest in manifest['outputs_sha256'].items():
        if name != 'clusters.json' and sha256(data / name) != digest:
            raise SystemExit('generated data hash mismatch: ' + name)
    if 'layouts.json' not in manifest['outputs_sha256']:
        raise SystemExit('layouts.json missing; run build-atlas-layout.py first')
    variants = json.loads((data / 'variants.json').read_text())['variants']
    features = json.loads((data / 'features.json').read_text())['variants']
    dist = json.loads((data / 'distances.json').read_text())
    layouts = json.loads((data / 'layouts.json').read_text())
    order, matrix = dist['order'], dist['matrix']
    n = len(order)
    index = {v: i for i, v in enumerate(order)}
    games = {v['variant_id']: v['game_id'] for v in variants}
    player_only = {v['variant_id']: set(v.get('player_entity_tokens') or []) for v in variants}
    game_list = [games[v] for v in order]
    tokens_of = {}
    for v in order:
        tokens_of[v] = set()
        for c, toks in features[v]['categories'].items():
            for t in toks:
                category_of[t] = c
                tokens_of[v].add(t)

    merges = average_linkage(matrix)
    base_weights = dist['weights']
    perturbed = []
    for c in base_weights:
        for f in (1 - WEIGHT_SHIFT, 1 + WEIGHT_SHIFT):
            w = dict(base_weights, **{c: base_weights[c] * f})
            perturbed.append(('%s x%.1f' % (c, f), average_linkage(weighted_matrix(order, dist['categories_upper_triangle'], w))))

    levels, assignment = [], {}
    for li, h in enumerate(LEVELS):
        groups = cut(merges, n, h)
        kept = qualifying(groups, game_list)
        runs = [('height %.3f' % (h - HEIGHT_SHIFT), cut(merges, n, h - HEIGHT_SHIFT)),
                ('height %.3f' % (h + HEIGHT_SHIFT), cut(merges, n, h + HEIGHT_SHIFT))]
        runs += [(label, cut(m, n, h)) for label, m in perturbed]
        level_id = 'h%.2f' % h
        clusters = []
        for k, g in enumerate(kept):
            cid = '%s-%02d' % (level_id, k + 1)
            members = {order[i] for i in g}
            overlaps = {label: max(jaccard(set(g), set(x)) for x in run) for label, run in runs}
            clusters.append({'id': cid, 'members': sorted(members), 'g': g, 'set': members,
                             'stability': {'min_jaccard': round(min(overlaps.values()), 4),
                                           'mean_jaccard': round(statistics.mean(overlaps.values()), 4),
                                           'weakest_run': min(overlaps, key=lambda x: (overlaps[x], x)),
                                           'stable': min(overlaps.values()) >= STABLE_JACCARD}})
            for v in members:
                assignment[(li, v)] = cid
        for c in clusters:
            members, g = c['set'], c['g']
            named, common, split = describe(members, set(order) - members, tokens_of, games, player_only)
            mean_in = {order[i]: statistics.mean(matrix[i][j] for j in g if j != i) for i in g}
            boundary = []  # on average closer to another group than to its own (negative silhouette)
            for v in sorted(members):
                i = index[v]
                best = min(((statistics.mean(matrix[i][j] for j in o['g']), o['id'])
                            for o in clusters if o is not c), default=None)
                if best and best[0] < mean_in[v]:
                    boundary.append({'variant_id': v, 'nearest_other_group': best[1],
                                     'mean_distance_to_other_group': round(best[0], 6),
                                     'mean_distance_in_group': round(mean_in[v], 6)})
            heights = [matrix[i][j] for i in g for j in g if i < j]
            c.update({'size_variants': len(members), 'size_games': len({games[v] for v in members}),
                      'name_tokens': named, 'common_tokens': common, 'split_tokens': split,
                      'representative': min(sorted(members), key=lambda v: mean_in[v]),
                      'boundary': boundary, 'mean_internal_distance': round(statistics.mean(heights), 6)})
        unclustered = []
        for g in groups:
            if g in kept:
                continue
            gs = {game_list[i] for i in g}
            for i in g:
                unclustered.append({'variant_id': order[i], 'reason': 'group below minimum size',
                                    'group_games': len(gs), 'group_variants': len(g)})
        levels.append({'id': level_id, 'height': h, 'clusters': clusters,
                       'unclustered': sorted(unclustered, key=lambda x: x['variant_id'])})
    for li, level in enumerate(levels):  # parent group at the next coarser level (cuts are nested)
        for c in level['clusters']:
            c['parent'] = assignment.get((li + 1, c['members'][0])) if li + 1 < len(levels) else None
            c['children'] = [x['id'] for x in levels[li - 1]['clusters'] if li and x['members'][0] in c['set']]

    # Trial axes.
    points = layouts['variants']
    for v in variants:
        vid = v['variant_id']
        axes = points[vid]['axes']
        if vid not in index:
            axes['isolation'] = {'value': None, 'null_reason': 'not comparable', 'scope': 'stage-1 main rules'}
            continue
        value, near = isolation(order, game_list, matrix, index[vid])
        if value is None:
            axes['isolation'] = {'value': None, 'null_reason': 'fewer than 3 comparable other games',
                                 'scope': 'surveyed variants'}
        else:
            axes['isolation'] = {'value': value, 'neighbours': near, 'scope': 'surveyed variants'}
    for axis in EXTRA_AXES:
        values = [p['axes'][axis]['value'] for p in points.values() if p['axes'][axis]['value'] is not None]
        layouts['axis_ranges'][axis] = {'min': min(values), 'max': max(values), 'available': len(values),
                                        'null': len(points) - len(values)}
    layouts['axes'].update(EXTRA_AXES)  # offered in the viewer (author, 2026-10-23); the default pair is unchanged

    # Evaluation: correlations of the trial axes, and how far groups hold together in 2D.
    vmap = {v['variant_id']: v for v in variants}
    both = [v for v in order if points[v]['axes']['isolation']['value'] is not None]
    iso = [points[v]['axes']['isolation']['value'] for v in both]
    rows = [vmap[v]['row_count'] for v in both]
    active = [sum(1 for s in vmap[v]['category_states'].values() if s == 'known_present') for v in both]
    author = [1 if vmap[v]['author_statement_only'] else 0 for v in both]
    dated = [(points[v]['axes']['year']['value'], i) for v, i in zip(both, iso) if points[v]['axes']['year']['value']]
    correlations = {
        'row_count~isolation': round(spearman(rows, iso), 4),
        'active_categories~isolation': round(spearman(active, iso), 4),
        'author_statement_only~isolation': round(spearman(author, iso), 4),
        'year~isolation': round(spearman([y for y, _ in dated], [i for _, i in dated]), 4),
        'isolation_median': {'author_statement_only': statistics.median([i for i, a in zip(iso, author) if a])
                             if any(author) else None,
                             'other': statistics.median([i for i, a in zip(iso, author) if not a])},
        'variants': len(both), 'method': 'Spearman rank correlation',
    }
    xy = {v: (points[v]['mechanics']['x'], points[v]['mechanics']['y']) for v in order
          if points[v]['mechanics']['projection_status'] == 'projected'}
    coherence = {}
    for li, level in enumerate(levels):
        inside2d, insideorig, expected = [], [], []
        for c in level['clusters']:
            for v in c['members']:
                if v not in xy:
                    continue
                x, y = xy[v]
                near2d = sorted((((xy[o][0] - x) ** 2 + (xy[o][1] - y) ** 2, o) for o in xy if o != v))[:5]
                inside2d.append(sum(assignment.get((li, o)) == c['id'] for _, o in near2d) / 5)
                i = index[v]
                nearo = sorted((matrix[i][j], order[j]) for j in range(n) if j != i)[:5]
                insideorig.append(sum(assignment.get((li, o)) == c['id'] for _, o in nearo) / 5)
                expected.append((len(c['members']) - 1) / (n - 1))
        coherence[level['id']] = {'same_group_share_of_5_nearest_2d': round(statistics.mean(inside2d), 4),
                                  'same_group_share_of_5_nearest_original': round(statistics.mean(insideorig), 4),
                                  'chance': round(statistics.mean(expected), 4)}

    for level in levels:
        for c in level['clusters']:
            del c['g'], c['set']
    doc = {'format_version': atlas.FORMAT_VERSION, 'clusters_version': CLUSTERS_VERSION,
           'feature_version': manifest['feature_version'],
           'method': {'linkage': LINKAGE, 'distance': 'distances.json matrix (original weighted Jaccard)',
                      'levels': LEVELS, 'min_games': MIN_GAMES, 'name_max_overall': NAME_MAX_OVERALL,
                      'name': 'tokens held by >= %.0f%% of the group\'s games, ranked by share in group minus '
                              'share outside (game-weighted); tokens held by >= %.0f%% of all games are excluded; '
                              'one per aspect (Input and Actions are one; picking up is one; the cause of scoring is one; '
                              'a rule removing the player and a failure termination are one), at most %d'
                              % (NAME_MIN_SHARE * 100, NAME_MAX_OVERALL * 100, NAME_TOKENS),
                      'stability': 'best membership Jaccard in each run: cut height ±%.3f and each category '
                                   'weight ±%.0f%%; stable if the minimum is >= %.1f'
                                   % (HEIGHT_SHIFT, WEIGHT_SHIFT * 100, STABLE_JACCARD),
                      'note': 'Generated summaries of shared rule skeletons, not genres or the author\'s '
                              'classification. Groups come from the original distances, never from 2D.'},
           'levels': levels}
    atlas.dump(data / 'clusters.json', doc)
    atlas.dump(data / 'layouts.json', layouts)
    manifest['clusters_version'] = CLUSTERS_VERSION
    manifest['clusters'] = {
        'generator': 'scripts/build-atlas-clusters.py', 'method': doc['method'],
        'counts': {level['id']: {'clusters': len(level['clusters']),
                                 'stable': sum(c['stability']['stable'] for c in level['clusters']),
                                 'clustered_variants': sum(c['size_variants'] for c in level['clusters']),
                                 'unclustered_variants': len(level['unclustered'])} for level in levels},
        'coherence_2d': coherence}
    manifest.pop('trial_axes', None)
    manifest['extra_axes'] = {'definitions': EXTRA_AXES, 'correlations': correlations,
                              'note': 'Isolation is offered in the viewer (author 2026-10-23); rule_count was removed '
                                      'after the axis review because it tracked record size (rho 0.84 with rows).'}
    for name in ('layouts.json', 'clusters.json'):
        manifest['outputs_sha256'][name] = sha256(data / name)
    atlas.dump(data / 'manifest.json', manifest, indent=1)  # root manifest last
    print('atlas trial 3: %s; isolation~rows rho %.3f' % (
        ', '.join('%s %d groups (%d stable, %d variants)' % (k, v['clusters'], v['stable'], v['clustered_variants'])
                  for k, v in manifest['clusters']['counts'].items()), correlations['row_count~isolation']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--data', type=Path, default=project / 'docs/data/atlas')
    main(parser.parse_args().data)
