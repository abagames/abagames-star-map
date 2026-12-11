#!/usr/bin/env python3
"""Omission audit for the Atlas tokens (docs/history/atlas-token-audits.md).

Uses the author's own per-game mechanic tags (sources/mechanic-tags-2023.json, a pinned snapshot of
github.com/abagames/action-mini-game-mechanic-tags, 2023) as an outside reference for "these games share a mechanic". For every tag with at least --min-size surveyed games it asks
whether the Atlas can see the tag:

- within: mean token distance between the tag's games;
- best F1: how well the single best token picks out the tag's games among all tagged games;
- nn hit: share of the tag's games whose 3 nearest tagged games include another of them;
- pw / pb: share of random groups of the same size that are as close / reach as high a best F1 (2000 draws; the random generator is seeded with the group size, so a
  result does not depend on the order of the tags).

A tag that is not better than random on both counts (pw > .05 and pb > .05) is something the tokens do not represent.
Pass --tag NAME to list one tag's games and the spread of their action categories.

Reads the tag snapshot, docs/data/works.json and the generated Atlas data. A tagged game is matched to a
catalog work by its exact play URL, then by its exact title. Python standard library only; writes nothing.

    python3 scripts/audit-omissions.py
"""
import argparse
import collections
import itertools
import json
import random
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--tags', default=str(ROOT / 'sources/mechanic-tags-2023.json'))
    ap.add_argument('--data', default=str(ROOT / 'docs/data/atlas'))
    ap.add_argument('--min-size', type=int, default=3)
    ap.add_argument('--draws', type=int, default=2000)
    ap.add_argument('--tag', help='list one tag in detail and stop')
    args = ap.parse_args()
    data = Path(args.data)
    snapshot = json.loads(Path(args.tags).read_text())
    commit = snapshot['commit']

    works = json.loads((ROOT / 'docs/data/works.json').read_text())['works']
    variants = [v for v in json.loads((data / 'variants.json').read_text())['variants'] if v.get('comparable')]
    feats = json.loads((data / 'features.json').read_text())['variants']
    dist = json.loads((data / 'distances.json').read_text())
    order = {v: i for i, v in enumerate(dist['order'])}
    meta = {v['variant_id']: v for v in variants}

    def norm(u):
        return (u or '').strip().rstrip('/').lower()

    by_url, by_title = collections.defaultdict(list), collections.defaultdict(list)
    for w in works:
        by_url[norm(w['link_url'])].append(w['id'])
        by_title[w['title'].strip().casefold()].append(w['id'])
    work_variant = {}
    for v in variants:  # one variant per game: the first the Atlas lists
        for c in v['catalog_work_ids']:
            work_variant.setdefault(c, v['variant_id'])

    unmatched = set()

    def variant_of(game):
        for w in by_url.get(norm(game['link_url']), []) + by_title.get(game['title'].strip().casefold(), []):
            if w in work_variant:
                return work_variant[w]
        unmatched.add(game['title'])
        return None

    game_variant = {g['title']: variant_of(g) for g in snapshot['games']}
    raw = {t['tag'].replace(':', '_').replace(' ', '_'): t for t in snapshot['tags']}
    tags = {t: sorted({game_variant[g] for g in v['games']} - {None}) for t, v in raw.items()}
    universe = sorted({x for s in tags.values() for x in s})
    tokens = {v: {c + '::' + t for c, ts in feats[v]['categories'].items() for t in ts} for v in universe}
    held = collections.Counter(x for v in universe for x in tokens[v])

    def d(a, b):
        return dist['matrix'][order[a]][order[b]]

    def measure(members):
        group = set(members)
        within = statistics.mean(d(a, b) for a, b in itertools.combinations(members, 2))
        best = (0.0, None, 0.0, 0.0)
        for x, k in sorted(collections.Counter(x for v in members for x in tokens[v]).items()):
            p, r = k / held[x], k / len(group)
            f = 2 * p * r / (p + r)
            if f > best[0]:
                best = (f, x, p, r)
        return within, best

    if args.tag:
        print(args.tag, '|', raw[args.tag]['description'])
        for v in tags[args.tag]:
            acts = sorted(x.split('=', 1)[1] for x in feats[v]['categories'].get('Input', {})
                          if x.startswith('signal>action='))
            print('  %-24s %s' % (meta[v]['title'], ', '.join(acts)))
        return

    null = {}
    rows = []
    for t, members in sorted(tags.items()):
        n = len(members)
        if n < args.min_size:
            continue
        if n not in null:
            rng = random.Random(n)
            null[n] = [measure(rng.sample(universe, n)) for _ in range(args.draws)]
        within, best = measure(members)
        group = set(members)
        hit = sum(any(b in group for _, b in sorted((d(a, b), b) for b in universe if b != a)[:3])
                  for a in members) / n
        pw = sum(w <= within for w, _ in null[n]) / args.draws
        pb = sum(b[0] >= best[0] for _, b in null[n]) / args.draws
        rows.append((t, n, within, hit, best, pw, pb))

    base = statistics.mean(d(a, b) for a, b in itertools.combinations(universe, 2))
    print('tag snapshot commit %s; tags %d; tagged surveyed games %d; unmatched tagged games %d'
          % (commit, len(raw), len(universe), len(unmatched)))
    print('mean token distance between tagged games %.3f; tags with >= %d games: %d'
          % (base, args.min_size, len(rows)))
    weak = [r for r in rows if r[5] > .05 and r[6] > .05]
    print('not better than random on both counts: %d' % len(weak))
    print('%-28s %3s %6s %5s %5s %5s %5s  %s' % ('tag', 'n', 'within', 'nnhit', 'pw', 'bestF1', 'pb',
                                                'best token (precision/recall)'))
    for t, n, w, h, b, pw, pb in sorted(rows, key=lambda r: -(r[5] + r[6])):
        print('%-28s %3d %6.3f %5.2f %5.2f %5.2f %5.2f  %s (%.2f/%.2f)%s'
              % (t, n, w, h, pw, b[0], pb, b[1], b[2], b[3], '  WEAK' if pw > .05 and pb > .05 else ''))


if __name__ == '__main__':
    main()
