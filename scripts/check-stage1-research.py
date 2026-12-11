#!/usr/bin/env python3
"""Read-only checks for the manually reviewed stage-1 ledger.

Checks bookkeeping and selected required classifications, not source truth or
semantic enumeration. Run check-game-mechanics.py separately for record schema.
"""
import argparse
import copy
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M = ROOT / 'games/mechanics'
CATEGORIES = {'Input', 'Actions', 'Interactions', 'Role transitions',
              'Resource conversion', 'Space/Time', 'Scoring', 'Progression'}
SLOTS = {'gameplay_mappings', 'functional_actions', 'main_interactions',
         'ongoing_relationships', 'same_instance_changes', 'main_state_categories',
         'inputs_outputs_consumption', 'space_and_persistence', 'time_and_timing',
         'score_triggers', 'score_modifiers', 'structure', 'advancement',
         'difficulty', 'termination_and_penalties'}
STATUSES = {'not_started', 'started', 'required_items_confirmed',
            'required_items_incomplete', 'source_unavailable', 'out_of_scope'}


def load(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


# KB pages cited by entries made before this repository was split from the knowledge base (see that file).
KB_ORIGIN = set(json.loads((ROOT / 'sources/kb-origin-paths.json').read_text())['paths'])


def local(path):
    if path in KB_ORIGIN:
        return None
    result = (ROOT / path).resolve()
    assert result.is_relative_to(ROOT) and result.is_file(), 'unsafe/missing path'
    return result


def pointer(data, path):
    assert path.startswith('/'), 'invalid pointer'
    for part in path[1:].split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        data = data[int(part)] if isinstance(data, list) else data[part]
    return data


def pending(value):
    if isinstance(value, dict):
        return value.get('classification_status') == 'pending' or any(pending(v) for v in value.values())
    return isinstance(value, list) and any(pending(v) for v in value)


def check(ledger, checks):
    for seed in ledger['seed_files']:
        assert digest(local(seed['path'])) == seed['sha256'], 'stale seed snapshot'
    rows = list(csv.DictReader((ROOT / 'sources/game-chronology-placement.csv').open()))
    expected = {r['work_id'] for r in rows}
    targets = ledger['candidates']
    ids = [t['target_id'] for t in targets]
    assert len(ids) == len(set(ids)), 'duplicate target'
    catalog = [i for t in targets for i in t['catalog_work_ids']]
    assert len(catalog) == len(expected) and set(catalog) == expected, 'catalog coverage lost'
    history = {i for h in ledger['addition_history'] for i in h['target_ids']}
    assert history == set(ids), 'addition history mismatch'
    for t in targets:
        assert t['stage1_status'] in STATUSES, 'unknown target status'
        assert t['basis'], 'missing target basis'
        for b in t['basis']:
            if 'path' in b:
                local(b['path'])
        if t['stage1_status'] in {'out_of_scope', 'source_unavailable', 'required_items_incomplete'}:
            assert t['stop_reason'], 'missing stop reason'
        for p in t['record_paths']:
            local(p)
    registry = load(M / 'registry.json')
    required = {(w['game_id'], v['variant_id']) for w in registry['works']
                if w['record_kind'] == 'researched' for v in w['variants']}
    actual = [(r['game_id'], r['variant_id']) for r in checks['variants']]
    assert len(actual) == len(set(actual)) and set(actual) == required, 'checklist coverage lost'
    assert checks['profile'] == 'stage1-core-sets-v1', 'wrong profile'
    for review in checks['variants']:
        path = local(review['record_path'])
        assert digest(path) == review['record_sha256'], 'stale record review'
        record = load(path)
        assert (record['game_id'], record['variant_id']) == (review['game_id'], review['variant_id']), 'identity mismatch'
        claims = {c['id']: c for c in record['evidence']['items']}
        groups = review['groups']
        assert len(groups) == 8 and {g['category'] for g in groups} == CATEGORIES, 'required category missing'
        slots = [s for g in groups for s in g['slots']]
        assert len(slots) == len(SLOTS) and {s['name'] for s in slots} == SLOTS, 'required slot missing'
        all_known = True
        for slot in slots:
            status = slot['status']
            assert status in {'confirmed', 'known_absent', 'incomplete', 'not_reviewed'}, 'wrong slot status'
            assert slot['scope'] and slot['reason'] and slot['selection'], 'missing scope/selection'
            values = [pointer(record, p) for p in slot['selection']]
            # The Atlas drops a variant whose listed record_ids differ from the selected items
            # (check_selection_mismatch); catch it here. An empty record_ids lists nothing and is not compared.
            items = values[0] if len(values) == 1 else None
            if slot['record_ids'] and isinstance(items, list) and all(isinstance(x, dict) and 'id' in x for x in items):
                assert set(slot['record_ids']) == {x['id'] for x in items}, 'record_ids differ from the record'
            for eid in slot['claim_ids']:
                assert eid in claims, 'dangling claim'
                assert any(p == t or p.startswith(t + '/') or t.startswith(p + '/')
                           for p in slot['selection'] for t in claims[eid]['targets']), 'unrelated claim'
            if status in {'confirmed', 'known_absent'}:
                assert slot['claim_ids'] and all(claims[e]['status'] == 'explicit' for e in slot['claim_ids']), 'non-explicit confirmation'
                assert all(v is not None for v in values), 'unknown is not confirmed'
                assert not any(pending(v) for v in values), 'pending slot confirmed'
                if status == 'known_absent':
                    assert all(v == [] for v in values), 'false absence'
                if slot['name'] in {'main_state_categories', 'functional_actions'}:
                    for item in values[0]:
                        assert item['category'] is not None, 'pending classification confirmed'
                        if slot['name'] == 'functional_actions':
                            assert isinstance(item['automatic'], bool) and isinstance(item['continuous'], bool), 'action flags unknown'
                            assert item['effects'], 'main action effects missing'
            else:
                all_known = False
        eligible = all_known and review['second_read'] == 'completed'
        assert (review['profile_status'] == 'eligible') == eligible, 'profile status overclaims review'
        assert (review['stage1_status'] == 'required_items_confirmed') == eligible, 'stage1 status mismatch'
        for t in targets:
            if review['record_path'] in t['record_paths'] and eligible:
                assert t['stage1_status'] in {'required_items_confirmed', 'required_items_incomplete'}, 'target status disagrees'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    ledger, reviews = load(M / 'stage1-targets.json'), load(M / 'stage1-checks.json')
    check(ledger, reviews)
    if args.self_test:
        def slot(d):
            return next(v for v in d['variants'] if v['profile_status'] == 'eligible')['groups'][0]['slots'][0]
        mutations = [
            lambda l, d: l['candidates'].pop(0),
            lambda l, d: d['variants'][0].update(record_sha256='0' * 64),
            lambda l, d: slot(d).update(status='known_absent'),
            lambda l, d: slot(d).update(claim_ids=['missing']),
            lambda l, d: slot(d).update(status='not_reviewed'),
            lambda l, d: d['variants'][0]['groups'].pop(),
            lambda l, d: next(s for g in d['variants'][0]['groups'] for s in g['slots'] if s['record_ids'])['record_ids'].append('missing-item'),
        ]
        for mutate in mutations:
            a, b = copy.deepcopy(ledger), copy.deepcopy(reviews)
            mutate(a, b)
            try:
                check(a, b)
            except (AssertionError, KeyError, IndexError):
                continue
            raise AssertionError('corruption unexpectedly accepted')
        print(f'self-test: {len(mutations)} ledger/review corruptions rejected')
    print(f'check-stage1-research: OK — {len(ledger["candidates"])} candidates; '
          f'{len(reviews["variants"])} reviews; '
          f'{sum(v["profile_status"] == "eligible" for v in reviews["variants"])} eligible')


if __name__ == '__main__':
    main()
