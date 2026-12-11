#!/usr/bin/env python3
"""Atlas trial 1 checks reported in docs/history/atlas-plan-and-trials.md (試行1).

Reads the generated data (default docs/data/atlas) and prints: token and
distance summaries, per-category behaviour, vocabulary-version mixing, record
granularity, and top-3 neighbour overlap under +/-20% category weights.
Python standard library only; writes nothing.
"""
import argparse
import collections
import importlib.util
import json
import re
import statistics
from pathlib import Path

project = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_atlas', project / 'scripts/build-atlas.py')
atlas = importlib.util.module_from_spec(spec)
spec.loader.exec_module(atlas)
C, W = atlas.CATEGORIES, atlas.WEIGHTS
# Values usable only in records declaring vocabulary 0.3 (vocabulary.json changes 0.2 -> 0.3).
V03 = {'source', 'force_field', 'shield', 'breaker', 'linked_to', 'follows', 'force', 'load'}


def spearman(a, b):
    def rank(xs):
        order = sorted(range(len(xs)), key=lambda i: xs[i])
        r, i = [0.0] * len(xs), 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2
            i = j + 1
        return r
    ra, rb = rank(a), rank(b)
    ma, mb = statistics.mean(ra), statistics.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    return num / (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** .5


def main(data):
    variants = {v['variant_id']: v for v in json.loads((data / 'variants.json').read_text())['variants']}
    features = json.loads((data / 'features.json').read_text())['variants']
    dist = json.loads((data / 'distances.json').read_text())
    neighbours = json.loads((data / 'neighbors.json').read_text())['variants']
    order, matrix = dist['order'], dist['matrix']
    n = len(order)
    games = [variants[v]['game_id'] for v in order]
    sets = {v: {c: set(features[v]['categories'][c]) for c in C} for v in order}

    print('== tokens')
    toks = [variants[v]['token_count'] for v in order]
    rows = [variants[v]['row_count'] for v in order]
    print('tokens/variant median %s (min %s, max %s); token rows median %s (max %s)' % (
        statistics.median(toks), min(toks), max(toks), statistics.median(rows), max(rows)))
    tri = dist['categories_upper_triangle']
    for c in C:
        counts = collections.Counter(t for v in order for t in sets[v][c])
        xs = [x for x in tri[c] if x is not None]
        near = [x['categories'][c] for e in neighbours.values() for x in e['nearest'] if x['categories'][c] is not None]
        print('%-20s distinct %4d | empty %3d | all pairs: median d %.2f, d=1 %.2f | top-3: median d %.2f, d=1 %.2f'
              % (c, len(counts), sum(1 for v in order if not sets[v][c]), statistics.median(xs),
                 sum(1 for x in xs if x == 1) / len(xs), statistics.median(near),
                 sum(1 for x in near if x == 1) / len(near)))

    print('== distances')
    pairs = [matrix[i][j] for i in range(n) for j in range(i + 1, n)]
    nearest = [neighbours[v]['nearest'][0]['distance'] for v in order]
    print('all pairs median %.3f; nearest-1 median %.3f (min %.3f, max %.3f); cross-game D=0 pairs %d; '
          'ties beyond 3rd %d' % (statistics.median(pairs), statistics.median(nearest), min(nearest), max(nearest),
                                  sum(1 for i in range(n) for j in range(i + 1, n)
                                      if matrix[i][j] == 0 and games[i] != games[j]),
                                  sum(1 for v in order if neighbours[v]['tie_beyond_cutoff'])))

    print('== vocabulary versions')
    version = {v: variants[v]['vocabulary_version'] for v in order}
    print(dict(collections.Counter(version.values())))
    for vv in sorted(set(version.values())):
        ids = [v for v in order if version[v] == vv]
        nb = [x['variant_id'] for v in ids for x in neighbours[v]['nearest']]
        same = sum(1 for x in nb if version[x] == vv)
        print('%s: top-3 neighbours of the same version %d/%d = %.3f (base rate %.3f)' % (
            vv, same, len(nb), same / len(nb), (len(ids) - 1) / (n - 1)))

    def strip(t):
        if t == 'score_modifier=visibility' or re.search(r'\|(linked_to|follows)\|', t) or t in ('state=force', 'state=load'):
            return None
        if t.startswith(('interaction=', 'relation=')) and set(t.split('=', 1)[1].split('|')) & V03:
            return None  # a single-role fragment that exists only through a 0.3 role
        for x in V03:
            t = re.sub(r'(?<=[{+])' + x + r'(?=[+}])', '', t)
        return t.replace('++', '+').replace('{+', '{').replace('+}', '}')
    affected = [v for v in order if any(strip(t) != t for c in C for t in sets[v][c])]
    stripped = {v: {c: {strip(t) for t in sets[v][c]} - {None} for c in C} for v in order}

    def top3(v, s):
        best = {}
        for o in order:
            if variants[o]['game_id'] == variants[v]['game_id']:
                continue
            key = (atlas.distance(s[v], s[o])['distance'], variants[o]['game_id'], o)
            g = variants[o]['game_id']
            if g not in best or key < best[g]:
                best[g] = key
        return {g for _, g, _ in sorted(best.values())[:3]}
    overlap = []
    for v in affected:
        before = {x['game_id'] for x in neighbours[v]['nearest']}
        after = top3(v, stripped)
        overlap.append(len(before & after) / 3)
        if before != after:
            print('  changed without 0.3-only values: %s %s -> %s' % (variants[v]['title'], sorted(before), sorted(after)))
    print('records with 0.3-only values in tokens: %d (%d tokens); top-3 overlap without them: mean %.3f, '
          'identical %d' % (len(affected), sum(1 for v in affected for c in C for t in sets[v][c] if strip(t) != t),
                            statistics.mean(overlap), sum(1 for x in overlap if x == 1)))

    print('== granularity')
    q1, q3 = sorted(toks)[n // 4], sorted(toks)[3 * n // 4]
    print('spearman(token rows, nearest-1 D) %.3f; spearman(tokens, nearest-1 D) %.3f' % (
        spearman(rows, nearest), spearman(toks, nearest)))
    small = [v for v in order if variants[v]['token_count'] <= q1]
    partner = [variants[x['variant_id']]['token_count'] for v in small for x in neighbours[v]['nearest']]
    print('tokens Q1 %d, Q3 %d; nearest-1 median: small %.3f, large %.3f; small records\' top-3 also small %.2f' % (
        q1, q3, statistics.median(d for d, t in zip(nearest, toks) if t <= q1),
        statistics.median(d for d, t in zip(nearest, toks) if t >= q3),
        sum(1 for p in partner if p <= q1) / len(partner)))

    print('== weights +/-20%')
    cat = {c: [[None] * n for _ in range(n)] for c in C}
    k = 0
    for i in range(n):
        for j in range(i + 1, n):
            for c in C:
                cat[c][i][j] = cat[c][j][i] = tri[c][k]
            k += 1

    def top_sets(w):
        m = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                num = den = 0.0
                for c in C:
                    x = cat[c][i][j]
                    if x is not None:
                        num += w[c] * x
                        den += w[c]
                m[i][j] = m[j][i] = num / den
        return [{g for _, g, _ in atlas.rank_neighbours(order, games, m, i)[0]} for i in range(n)]
    base = top_sets(W)
    for c in C:
        for f in (0.8, 1.2):
            other = top_sets(dict(W, **{c: W[c] * f}))
            ov = [len(a & b) / 3 for a, b in zip(base, other)]
            print('%-20s x%.1f: mean overlap %.3f, identical sets %.3f, min %.2f' % (
                c, f, statistics.mean(ov), sum(1 for a, b in zip(base, other) if a == b) / n, min(ov)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=project / 'docs/data/atlas')
    main(parser.parse_args().data)
