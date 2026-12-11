#!/usr/bin/env python3
"""Atlas trial 2: Mechanics projection (UMAP) and the initial Axes, written to layouts.json.

Run after build-atlas.py, with the pinned environment (never pip into the project):

  UV_CACHE_DIR=... uv run --no-project --python 3.12 \\
    --with umap-learn==0.5.7 --with numpy==2.0.2 --with scipy==1.14.1 --with scikit-learn==1.5.2 \\
    --with numba==0.60.0 --with llvmlite==0.43.0 --with pynndescent==0.5.13 \\
    --with joblib==1.4.2 --with threadpoolctl==3.5.0 --with tqdm==4.66.5 \\
    python scripts/build-atlas-layout.py

Reads docs/data/atlas/{manifest,variants,features,distances}.json and the canonical records; writes
layouts.json and adds the projection to manifest.json (written last). The specification is
docs/atlas-spec.md; the original contract is in docs/history/atlas-plan-and-trials.md
("射影条件と配置の更新", "初期Axesの定義").
"""
import argparse
import hashlib
import importlib.metadata
import importlib.util
import json
import math
import sys
import warnings
from pathlib import Path

import numpy as np

project = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_atlas', project / 'scripts/build-atlas.py')
atlas = importlib.util.module_from_spec(spec)
spec.loader.exec_module(atlas)

PROJECTION_VERSION = 'umap-precomputed-0.2'
SEED = 42
EVALUATION_SEEDS = [42, 0, 1, 2, 3]
PACKAGES = ['umap-learn', 'numpy', 'scipy', 'scikit-learn', 'numba', 'llvmlite', 'pynndescent',
            'joblib', 'threadpoolctl', 'tqdm']
AXES, DEFAULT_AXES, axes_for = atlas.AXES, atlas.DEFAULT_AXES, atlas.axes_for


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def knn(matrix, k):
    """Indices of the k nearest other points for every row (ties by index)."""
    m = np.array(matrix, dtype=float)
    np.fill_diagonal(m, np.inf)
    return np.argsort(m, axis=1, kind='stable')[:, :k]


def project_once(distances, seed, n_neighbors, min_dist):
    import umap
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        reducer = umap.UMAP(metric='precomputed', n_components=2, n_neighbors=n_neighbors, min_dist=min_dist,
                            random_state=seed)
        coords = reducer.fit_transform(distances)
    return coords, sorted({str(w.message).split('\n')[0] for w in caught})


def main(data):
    manifest = json.loads((data / 'manifest.json').read_text())
    for name, digest in manifest['outputs_sha256'].items():
        if name != 'layouts.json' and sha256(data / name) != digest:
            raise SystemExit('generated data hash mismatch: ' + name)
    variants = json.loads((data / 'variants.json').read_text())['variants']
    features = json.loads((data / 'features.json').read_text())['variants']
    dist = json.loads((data / 'distances.json').read_text())
    order = dist['order']
    if order != manifest['order']:
        raise SystemExit('distance order differs from manifest')
    n = len(order)
    games = {v['variant_id']: v['game_id'] for v in variants}

    # Matrix checks (plan: finite, symmetric, zero diagonal; never replace null).
    m = dist['matrix']
    if any(x is None for row in m for x in row):
        raise SystemExit('null distance in matrix; not projected')
    d = np.array(m, dtype=float)
    checks = {'finite': bool(np.isfinite(d).all()), 'symmetric': bool((d == d.T).all()),
              'zero_diagonal': bool((np.diag(d) == 0).all()), 'range_0_1': bool(((d >= 0) & (d <= 1)).all())}
    if not all(checks.values()):
        raise SystemExit('distance matrix check failed: %s' % checks)
    projectable = n >= 5 and len({games[v] for v in order}) >= 3

    # Author 2026-10-23: n_neighbors=5 (local agreement over the plan's trial value 15); min_dist kept.
    n_neighbors, min_dist = min(5, n - 1), 0.1
    runs, layout, warn = {}, None, []
    if projectable:
        from sklearn.manifold import trustworthiness
        original = {k: knn(d, k) for k in (3, 10, 15)}
        for seed in EVALUATION_SEEDS:
            coords, caught = project_once(d, seed, n_neighbors, min_dist)
            finite = np.isfinite(coords).all(axis=1)
            e = np.sqrt(((coords[:, None, :] - coords[None, :, :]) ** 2).sum(-1))
            agreement = {}
            for k, nn in original.items():
                twod = knn(e, k)
                agreement[str(k)] = round(float(np.mean([len(set(a) & set(b)) / k for a, b in zip(nn, twod)])), 4)
            runs[seed] = {'coords': coords, 'finite': finite, 'warnings': caught, 'knn_agreement': agreement,
                          'trustworthiness_15': round(float(trustworthiness(d, coords, n_neighbors=15,
                                                                            metric='precomputed')), 4)}
            if seed == SEED:
                layout, warn = coords, caught
        base = knn(np.sqrt(((layout[:, None, :] - layout[None, :, :]) ** 2).sum(-1)), 10)
        for seed, run in runs.items():
            e = np.sqrt(((run['coords'][:, None, :] - run['coords'][None, :, :]) ** 2).sum(-1))
            run['knn10_agreement_with_seed_42'] = round(float(np.mean(
                [len(set(a) & set(b)) / 10 for a, b in zip(base, knn(e, 10))])), 4)

    records = {v['variant_id']: json.loads((atlas.ROOT / v['record_path']).read_text()) for v in variants}
    points = {}
    for v in variants:
        vid = v['variant_id']
        entry = {'game_id': v['game_id']}
        if vid in order and layout is not None:
            i = order.index(vid)
            if runs[SEED]['finite'][i]:
                entry['mechanics'] = {'x': round(float(layout[i, 0]), 6), 'y': round(float(layout[i, 1]), 6),
                                      'projection_status': 'projected'}
            else:
                entry['mechanics'] = {'x': None, 'y': None, 'projection_status': 'projection_failed'}
        else:
            entry['mechanics'] = {'x': None, 'y': None, 'projection_status':
                                  'not_comparable' if vid not in order else 'not_enough_comparable_variants'}
        entry['axes'] = axes_for(v, features[vid], records[vid])
        points[vid] = entry

    ranges = {}
    for axis in AXES:
        values = [p['axes'][axis]['value'] for p in points.values() if p['axes'][axis]['value'] is not None]
        ranges[axis] = {'min': min(values), 'max': max(values), 'available': len(values),
                        'null': len(points) - len(values)} if values else None

    projection = {
        'version': PROJECTION_VERSION, 'method': 'UMAP', 'metric': 'precomputed', 'n_components': 2,
        'n_neighbors': n_neighbors, 'min_dist': min_dist, 'random_state': SEED,
        'packages': {p: importlib.metadata.version(p) for p in PACKAGES},
        'python': sys.version.split()[0], 'order': order, 'matrix_checks': checks, 'projectable': projectable,
        'warnings': warn, 'alignment': None, 'previous_version': None,
        'evaluation': {str(s): {k: r[k] for k in ('knn_agreement', 'trustworthiness_15',
                                                  'knn10_agreement_with_seed_42', 'warnings')}
                       for s, r in runs.items()},
        'note': 'Coordinates are for exploration only; they carry no axis meaning. Display offsets are not stored.',
    }
    doc = {'format_version': atlas.FORMAT_VERSION, 'feature_version': manifest['feature_version'],
           'projection': {k: projection[k] for k in ('version', 'method', 'random_state')},
           'axes': AXES, 'default_axes': DEFAULT_AXES, 'axis_ranges': ranges, 'variants': points}
    atlas.dump(data / 'layouts.json', doc)
    for v in variants:
        p = points[v['variant_id']]
        v['mapped'] = p['mechanics']['projection_status'] == 'projected'
        v['axes_available'] = [a for a in DEFAULT_AXES if p['axes'][a]['value'] is not None] == DEFAULT_AXES
    variant_doc = json.loads((data / 'variants.json').read_text())
    variant_doc['variants'] = variants
    atlas.dump(data / 'variants.json', variant_doc, indent=1)
    manifest['projection_version'] = PROJECTION_VERSION
    manifest['projection'] = projection
    manifest['axes'] = {'definitions': AXES, 'default': DEFAULT_AXES, 'ranges': ranges}
    manifest['counts']['projected'] = sum(1 for p in points.values()
                                          if p['mechanics']['projection_status'] == 'projected')
    manifest['counts']['axes_available_default'] = sum(1 for v in variants if v['axes_available'])
    for name in ('variants.json', 'layouts.json'):
        manifest['outputs_sha256'][name] = sha256(data / name)
    # The trial-3 axes live in layouts.json, which was just rewritten: drop the trial-3 outputs together.
    for key in ('clusters', 'clusters_version', 'trial_axes'):
        manifest.pop(key, None)
    if manifest['outputs_sha256'].pop('clusters.json', None) or (data / 'clusters.json').exists():
        (data / 'clusters.json').unlink(missing_ok=True)
        print('removed clusters.json; run build-atlas-clusters.py', file=sys.stderr)
    atlas.dump(data / 'manifest.json', manifest, indent=1)  # root manifest last
    print('atlas trial 2: projected %d/%d; kNN agreement (seed 42) %s; trustworthiness %s' % (
        manifest['counts']['projected'], len(variants), runs[SEED]['knn_agreement'] if runs else None,
        runs[SEED]['trustworthiness_15'] if runs else None))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--data', type=Path, default=project / 'docs/data/atlas')
    main(parser.parse_args().data)
