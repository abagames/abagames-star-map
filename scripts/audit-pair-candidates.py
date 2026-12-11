#!/usr/bin/env python3
"""Candidate pairs for a "should these be close?" review of the Atlas (docs/history/atlas-token-audits.md).

Finds pairs worth reading with clues that the token distance does not use, or with a weakness of the distance itself:

- title: two games whose titles share a distinctive word (one held by at most --max-word-titles titles; a word of
  4+ letters also matches inside a one-word title such as BALLBLAST) but that are not among each other's
  --far nearest games;
- tag: two games that share a rare Mechanic tags token (held by at most --max-tag-games games) but are not among
  each other's --far nearest games;
- sparse: a game and one of its 3 nearest games whose closeness comes mostly (>= --sparse-share) from categories
  whose compared token sets have at most 2 tokens together, so one or two shared tokens decide the category.

A candidate is only something to read. Whether a difference is a rule difference, a recording inconsistency,
a missing token or an artefact of the distance is decided by reading the records and their sources.

Reads the generated Atlas data and scripts/build-atlas.py (for the distance). Python standard
library only; writes nothing.

    python3 scripts/audit-pair-candidates.py
"""
import argparse
import collections
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STOP = {'THE', 'OF', 'AND', 'IN', 'TO', 'A', 'ON', 'MY', 'ME', 'AT', 'IS', 'FOR', 'VS', 'GAME'}


def load_builder():
    spec = importlib.util.spec_from_file_location('build_atlas', ROOT / 'scripts/build-atlas.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data', default=str(ROOT / 'docs/data/atlas'))
    ap.add_argument('--far', type=int, default=10)
    ap.add_argument('--max-word-titles', type=int, default=4)
    ap.add_argument('--max-tag-games', type=int, default=8)
    ap.add_argument('--sparse-share', type=float, default=0.6)
    ap.add_argument('--limit', type=int, default=15)
    args = ap.parse_args()
    ba = load_builder()
    data = Path(args.data)
    feats = json.loads((data / 'features.json').read_text())['variants']
    dist = json.loads((data / 'distances.json').read_text())
    variants = json.loads((data / 'variants.json').read_text())['variants']
    title = {}
    for v in variants:
        title.setdefault(v['game_id'], v['title'])
    order, matrix = dist['order'], dist['matrix']
    gid = [feats[v]['game_id'] for v in order]
    games = sorted(set(gid))
    tokens = {v: {c: set(feats[v]['categories'].get(c) or {}) for c in ba.CATEGORIES} for v in order}

    # Game-level distance: the closest pair of variants.
    best = collections.defaultdict(dict)
    for i, a in enumerate(order):
        for j, b in enumerate(order):
            if gid[i] == gid[j] or matrix[i][j] is None:
                continue
            cur = best[gid[i]].get(gid[j])
            if cur is None or matrix[i][j] < cur[0]:
                best[gid[i]][gid[j]] = (matrix[i][j], a, b)
    rank = {g: {o: r for r, o in enumerate(sorted(best[g], key=lambda o: best[g][o][0]), 1)} for g in games}

    def pair_line(g, h):
        d, a, b = best[g][h]
        return '%.3f  ranks %d/%d  %s — %s' % (d, rank[g][h], rank[h][g], title[g], title[h])

    def far(g, h):
        return h in best[g] and rank[g][h] > args.far and rank[h][g] > args.far

    # title
    words = {}
    for g in games:
        words[g] = {w for w in re.split(r'[^A-Z0-9]+', title[g].upper()) if len(w) >= 2 and w not in STOP}
    df = collections.Counter(w for g in games for w in words[g])
    compact = {g: re.sub(r'[^A-Z0-9]', '', title[g].upper()) for g in games}
    title_pairs = {}
    for g in games:
        for h in games:
            if g >= h:
                continue
            shared = {w for w in words[g] & words[h] if df[w] <= args.max_word_titles}
            shared |= {w for w in words[g] if len(w) >= 4 and df[w] <= args.max_word_titles and w in compact[h] and w not in words[h]}
            shared |= {w for w in words[h] if len(w) >= 4 and df[w] <= args.max_word_titles and w in compact[g] and w not in words[g]}
            if shared and far(g, h):
                title_pairs[(g, h)] = sorted(shared)
    print('## title: shared distinctive title word, not within %d nearest either way (%d pairs)' % (args.far, len(title_pairs)))
    for (g, h), shared in sorted(title_pairs.items(), key=lambda kv: best[kv[0][0]][kv[0][1]][0])[:args.limit]:
        print('  ', pair_line(g, h), ' word', '/'.join(shared))

    # tag
    tag_games = collections.defaultdict(set)
    for v in order:
        for t in tokens[v]['Mechanic tags']:
            tag_games[t].add(feats[v]['game_id'])
    tag_pairs = {}
    for t, gs in tag_games.items():
        if len(gs) > args.max_tag_games:
            continue
        for g in gs:
            for h in gs:
                if g < h and far(g, h):
                    tag_pairs.setdefault((g, h), []).append((len(gs), t))
    print('\n## tag: shared rare Mechanic tags token (<= %d games), not within %d nearest either way (%d pairs)'
          % (args.max_tag_games, args.far, len(tag_pairs)))
    for (g, h), ts in sorted(tag_pairs.items(), key=lambda kv: (-len(kv[1]), min(n for n, _ in kv[1]), best[kv[0][0]][kv[0][1]][0]))[:args.limit]:
        print('  ', pair_line(g, h), ' tags', ', '.join('%s(%d)' % (t.split('=', 1)[1], n) for n, t in sorted(ts)))

    # sparse
    rows = []
    seen = set()
    for g in games:
        for h in sorted(best[g], key=lambda o: best[g][o][0])[:3]:
            key = tuple(sorted((g, h)))
            if key in seen:
                continue
            seen.add(key)
            d, a, b = best[g][h]
            pair = ba.distance(tokens[a], tokens[b])
            close_mass = sparse_mass = 0.0
            sparse_cats = []
            for c in pair['active_categories']:
                mass = ba.WEIGHTS[c] * (1 - pair['categories'][c])
                close_mass += mass
                if len(tokens[a][c] | tokens[b][c]) <= 2 and mass > 0:
                    sparse_mass += mass
                    sparse_cats.append(c)
            if close_mass and sparse_mass / close_mass >= args.sparse_share:
                rows.append((sparse_mass / close_mass, d, g, h, sparse_cats))
    print('\n## sparse: a 3-nearest pair whose closeness is >= %d%% from categories of <= 2 tokens together (%d pairs)'
          % (args.sparse_share * 100, len(rows)))
    for share, d, g, h, cats in sorted(rows, key=lambda r: (-r[0], r[1]))[:args.limit]:
        print('   %3d%%  %s  [%s]' % (share * 100, pair_line(g, h), ', '.join(cats)))


if __name__ == '__main__':
    main()
