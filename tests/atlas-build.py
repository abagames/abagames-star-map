"""Atlas checks: the plan's fixed synthetic cases and structural checks of the generated data
(trial 1 features/distances/neighbours, trial 2 layouts, trial 3 groups and trial axes).

Run: python3 tests/atlas-build.py [--data DIR]
Synthetic records are used only here; the production build accepts researched records only.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path

project = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_atlas', project / 'scripts/build-atlas.py')
atlas = importlib.util.module_from_spec(spec)
spec.loader.exec_module(atlas)
CATEGORIES = atlas.CATEGORIES
spec = importlib.util.spec_from_file_location('build_atlas_clusters', project / 'scripts/build-atlas-clusters.py')
clusters = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clusters)


def claim(cid, targets, status='explicit'):
    return {'id': cid, 'claim': cid, 'targets': targets, 'status': status, 'references': []}


def synthetic():
    """A minimal synthetic_example record covering every slot, and its all-confirmed check entry."""
    ev = ['c1']
    record = {
        'record_kind': 'synthetic_example', 'game_id': 'example', 'variant_id': 'v1', 'vocabulary_version': '0.3',
        'catalog_work_ids': [], 'survey_scope': {'target': {'platform': 'Web'}}, 'sources': [],
        'game': {'data': {'platforms': ['Web'], 'title': 'Example', 'year': 2001}},
        'input': {'data': {'devices': [{'id': 'kb', 'category': 'keyboard'}],
                           'signals': [{'id': 's1', 'device_id': 'device:kb', 'category': 'press'}],
                           'mappings': [{'id': 'm1', 'signal_ids': ['signal:s1'], 'action_ids': ['action:jump'],
                                         'temporal_mode': ['instantaneous'], 'evidence_ids': ev}]},
                  'evidence_ids': ev},
        'actions': {'items': [{'id': 'jump', 'category': 'move', 'continuous': False, 'automatic': False,
                               'effects': [{'operation': 'move', 'target': 'entity:hero'}], 'evidence_ids': ev}]},
        'entities': {'items': [{'id': 'hero', 'roles': ['player', 'target']},
                               {'id': 'coin', 'roles': ['collectible']},
                               {'id': 'foe', 'roles': ['enemy', 'hazard']}]},
        'role_transitions': {'items': [{'id': 'rt', 'entity': 'entity:foe', 'remove_roles': ['hazard'],
                                        'add_roles': ['target'], 'evidence_ids': ev}]},
        'interactions': {'data': {
            'items': [{'id': 'get', 'actor': 'entity:hero', 'target': 'entity:coin',
                       'trigger': {'category': 'collision'}, 'evidence_ids': ev,
                       'effects': [{'operation': 'destroy', 'target': 'entity:coin'},
                                   {'operation': 'score', 'target': 'state:score'}]}],
            'object_relationships': []}, 'evidence_ids': ev},
        'state_variables': {'items': [{'id': 'score', 'category': 'score', 'evidence_ids': ev}]},
        'conversions': {'items': []},
        'space': {'data': {'gameplay_dimensions': '2d', 'rendering': '2d', 'boundaries': ['bounded'],
                           'connectivity': ['continuous'], 'scrolling': 'none', 'camera': 'fixed',
                           'persistence': []}, 'evidence_ids': ev},
        'time': {'data': {'progression': 'realtime', 'input_dependency': 'independent', 'manipulation': [],
                          'timing_dependencies': []}, 'evidence_ids': ev},
        'scoring': {'data': {'events': [{'id': 'e', 'trigger': {'category': 'collection'}, 'evidence_ids': ev,
                                         'describes': ['interaction:get']}],
                             'modifiers': [], 'score_survival_relation': {'category': 'aligned'}},
                    'evidence_ids': ev},
        'progression': {'data': {'structure': ['endless'], 'advancement_conditions': [],
                                 'difficulty_changes': []}, 'evidence_ids': ev},
        'termination': {'data': {'conditions': [{'id': 'end', 'scope': 'run', 'outcome': 'failure',
                                                 'category': 'collision', 'evidence_ids': ev}],
                                 'penalties_without_termination': []}, 'evidence_ids': ev},
        'evidence': {'items': [claim('c1', ['/actions/items'])]},
    }
    groups = {}
    for name, (category, path) in atlas.SLOTS.items():
        groups.setdefault(category, []).append({'name': name, 'status': 'confirmed', 'selection': [path],
                                                'record_ids': [], 'claim_ids': ['c1'], 'scope': 'test'})
    check = {'groups': [{'category': c, 'slots': s} for c, s in groups.items()]}
    for slot in (s for g in check['groups'] for s in g['slots']):
        target = atlas.pointer(record, slot['selection'][0])
        if target == []:
            slot['status'] = 'known_absent'
    return record, check


def tokens(record, check=None):
    result = atlas.extract(record, check or synthetic()[1])
    return {c: set(t) for c, t in result['tokens'].items()}, result


def test_cases():
    base, check = synthetic()
    fa, result = tokens(base, check)
    assert all(s in ('known_present', 'known_absent') for s in result['states'].values()), result['states']
    assert not result['problems'] and not result['gaps']

    # Identical feature sets under different IDs: distance 0; same game goes to the separate list.
    other = copy.deepcopy(base)
    other['variant_id'] = 'v2'
    fb, _ = tokens(other, check)
    assert atlas.distance(fa, fb)['distance'] == 0
    order, games = ['v1', 'v2', 'x1'], ['example', 'example', 'other']
    matrix = [[0, 0, .5], [0, 0, .5], [.5, .5, 0]]
    top, same, _ = atlas.rank_neighbours(order, games, matrix, 0)
    assert [o for _, _, o in top] == ['x1'] and [o for _, o in same] == ['v2']

    # Within one category {a,b} vs {b,c} gives 2/3; a duplicate token changes nothing.
    a = {c: set() for c in CATEGORIES}
    b = {c: set() for c in CATEGORIES}
    a['Actions'], b['Actions'] = {'a', 'b'}, {'b', 'c'}
    assert abs(atlas.distance(a, b)['categories']['Actions'] - 2 / 3) < 1e-12
    a2 = dict(a, Actions={'a', 'b', 'b'})
    assert atlas.distance(a2, b)['distance'] == atlas.distance(a, b)['distance']

    # One side empty: 1. Both sides empty: not in the denominator.
    a['Scoring'] = {'s'}
    p = atlas.distance(a, b)
    assert p['categories']['Scoring'] == 1 and p['categories']['Input'] is None
    assert p['active_categories'] == ['Actions', 'Scoring']
    assert abs(p['distance'] - (1 * 2 / 3 + 1 * 1) / 2) < 1e-12
    assert atlas.distance({c: set() for c in CATEGORIES}, {c: set() for c in CATEGORIES})['distance'] is None

    # Unknown set / required slot unconfirmed: not converted to known_absent; excluded from candidates.
    unknown = copy.deepcopy(base)
    unknown['role_transitions']['items'] = None
    bad_check = copy.deepcopy(check)
    for s in (s for g in bad_check['groups'] for s in g['slots'] if s['name'] == 'same_instance_changes'):
        s['status'] = 'unknown'
    _, r = tokens(unknown, bad_check)
    assert r['states']['Role transitions'] == 'incomplete'

    # Only score_survival_relation (or deeper detail) uninvestigated: still placeable, tokens unchanged.
    detail = copy.deepcopy(base)
    detail['scoring']['data']['score_survival_relation'] = {'category': None}
    detail['scoring']['field_coverage'] = {'/score_survival_relation/category': 'not_investigated'}
    fd, r = tokens(detail, check)
    assert fd == fa and 'incomplete' not in r['states'].values()

    # Out-of-scope enemy AI / exceptions in free text or unselected fields: features unchanged.
    extra = copy.deepcopy(base)
    extra['actions']['items'][0]['notes'] = 'enemy AI chases the hero; rare exception in stage 9'
    extra['interactions']['data']['items'][0]['conditions'] = [{'refs': [], 'expression': 'stage==9'}]
    extra['causal_relations'] = {'items': [{'id': 'r', 'relation': 'risks'}]}
    extra['derived_patterns'] = {'items': [{'pattern': 'risk_reward_coupling'}]}
    assert tokens(extra, check)[0] == fa

    # A known move effect left only in prose: not a confirmed slot; back to record repair.
    prose = copy.deepcopy(base)
    prose['actions']['items'][0]['effects'] = []
    prose['actions']['items'][0]['notes'] = 'moves the hero up'
    _, r = tokens(prose, check)
    assert r['gaps'] and r['states']['Actions'] == 'incomplete'

    # Local IDs only renamed: features unchanged.
    renamed = json.loads(json.dumps(base).replace('"hero"', '"pc"').replace('entity:hero', 'entity:pc')
                         .replace('"jump"', '"hop"').replace('action:jump', 'action:hop'))
    assert tokens(renamed, check)[0] == fa

    # Platform / year / original name / image only: distance unchanged.
    meta = copy.deepcopy(base)
    meta['game']['data'].update(platforms=['Windows'], year=1999, title='Other')
    meta['entities']['items'][0]['original_name'] = 'Somebody'
    assert atlas.distance(fa, tokens(meta, check)[0])['distance'] == 0

    # Role add/remove reversed: different token, distinct from mere role coexistence.
    flipped = copy.deepcopy(base)
    t = flipped['role_transitions']['items'][0]
    t['remove_roles'], t['add_roles'] = t['add_roles'], t['remove_roles']
    ff = tokens(flipped, check)[0]
    assert ff['Role transitions'] != fa['Role transitions']
    assert not any('enemy' in x for x in fa['Role transitions'])  # entity role sets are not transitions

    # An effect and its describes summary in the same category: not two independent features.
    dup = copy.deepcopy(base)
    summary = copy.deepcopy(dup['interactions']['data']['items'][0])
    summary.update(id='get-summary', describes=['interaction:get'], trigger={'category': 'proximity'})
    dup['interactions']['data']['items'].append(summary)
    assert tokens(dup, check)[0] == fa
    # A scoring event describing an interaction is a different category (Scoring), kept by the plan's table.
    assert fa['Scoring'] == {'score_trigger=collection'}

    # Evidence rule: a row cited only by inferred claims gives no token; one explicit claim keeps it.
    inferred = copy.deepcopy(base)
    inferred['evidence']['items'].append(claim('c2', ['/actions/items'], 'inferred'))
    inferred['actions']['items'][0]['evidence_ids'] = ['c2']
    fi, r = tokens(inferred, check)
    assert not fi['Actions'] and r['evidence_excluded'] and r['states']['Actions'] == 'incomplete'
    inferred['actions']['items'][0]['evidence_ids'] = ['c2', 'c1']
    assert tokens(inferred, check)[0]['Actions'] == fa['Actions']

    # Labels: undecided rows are listed, not decided automatically; listed decisions apply.
    labelled = copy.deepcopy(base)
    labelled['interactions']['data']['items'][0]['effects'][1]['expression'] = 'receiver is _temp_ (unverified)'
    _, r = tokens(labelled, check)
    assert r['undecided'] and r['undecided'][0]['unit'] == '/interactions/data/items/0/effects/1'
    decisions = {('v1', '/interactions/data/items/0/effects/1/expression'):
                 ('exclude', '/interactions/data/items/0/effects/1', 'test')}
    r = atlas.extract(labelled, check, decisions)
    kept = set(r['tokens']['Interactions'])
    assert kept == fa['Interactions'] - {'interaction=player|score|state:score', 'interaction=target|score|state:score',
                                         'trigger_op=collision|score'}, kept
    decisions[('v1', '/interactions/data/items/0/effects/1/expression')] = ('keep', '/interactions/data/items/0',
                                                                            'test')
    assert set(atlas.extract(labelled, check, decisions)['tokens']['Interactions']) == fa['Interactions']

    # Check entry naming a record ID that the record does not have: reported, not silently accepted.
    wrong = copy.deepcopy(check)
    for s in (s for g in wrong['groups'] for s in g['slots'] if s['name'] == 'main_interactions'):
        s['record_ids'] = ['missing-id']
    assert atlas.extract(base, wrong)['problems']

    # Reasons use shared tokens only; common absence is never a shared mechanic.
    p = atlas.distance(fa, fb)
    reasons, differences = atlas.explain(atlas.extract(base, check)['tokens'], atlas.extract(other, check)['tokens'], p)
    assert reasons and not differences and all(r['shared'] for r in reasons)
    assert all(r['category'] != 'Role transitions' or r['shared'] for r in reasons)
    # tokens-0.3: a menu pause gives no token; a rule-level pause does.
    paused = copy.deepcopy(base)
    paused['time']['data']['manipulation'] = [{'category': 'pause', 'usage': 'menu', 'evidence_ids': ['c1']}]
    assert tokens(paused, check)[0] == fa
    paused['time']['data']['manipulation'][0]['usage'] = 'mechanic'
    assert 'time_manipulation=pause|mechanic' in tokens(paused, check)[0]['Space/Time']

    # tokens-0.4: an effect listed as an implementation constraint gives no token and is reported; the other
    # effects of the same row are kept.
    rule = {('v1', '/interactions/data/items/0/effects/0'): 'constraint'}
    kept = atlas.extract(base, check, constraint_exclusions=rule)
    assert 'interaction=player|destroy|collectible' not in kept['tokens']['Interactions']
    assert 'interaction=player|score|state:score' in kept['tokens']['Interactions']
    assert {x['token'] for x in kept['constraint_excluded']} >= {'interaction=player|destroy|collectible',
                                                                  'trigger_op=collision|destroy'}
    assert atlas.extract(base, check, constraint_exclusions={})['tokens'] == result['tokens']

    # tokens-0.5: a timing row recorded as the order of processing (sequence) gives no token; other timing rows do.
    timed = copy.deepcopy(base)
    timed['time']['data']['timing_dependencies'] = [
        {'category': 'sequence', 'refs': [], 'window': None, 'description': 'a before b', 'evidence_ids': ['c1']},
        {'category': 'duration', 'refs': [], 'window': None, 'description': 'hold time', 'evidence_ids': ['c1']}]
    st = tokens(timed, check)
    assert 'timing=duration' in st[0]['Space/Time'] and 'timing=sequence' not in st[0]['Space/Time']
    assert st[1]['sequence_rows'] == 1
    # tokens-0.6: the target role beside another role gives no token; an entity that is only a target keeps it.
    assert not any('target' in t.split('=', 1)[1].split('|') for t in result['tokens']['Interactions'])
    only = copy.deepcopy(base)
    only['entities']['items'][1]['roles'] = ['target']
    assert 'interaction=player|destroy|target' in tokens(only, check)[0]['Interactions']
    # A token from another role of the player's own entity is marked; the player's own token is not.
    shielded = copy.deepcopy(base)
    shielded['entities']['items'][0]['roles'] = ['player', 'shield']
    marks = {t: [x.get('player_entity', False) for x in srcs]
             for t, srcs in atlas.extract(shielded, check)['tokens']['Interactions'].items()}
    assert marks['interaction=shield|destroy|collectible'] == [True] and marks['interaction=player|destroy|collectible'] == [False]

    # Axes: unknown values stay null (not 0); a confirmed zero of automatic actions gives Automation 0.
    def axes(record, chk=check):
        r = atlas.extract(record, chk)
        return atlas.axes_for({'category_states': r['states']}, {'categories': r['tokens']}, record)
    ax = axes(base)
    assert ax['automation']['value'] == 0 and ax['signal_variety']['value'] == 1
    assert ax['role_swaps']['value'] == 1
    # Only transitions that both drop and gain roles are swaps; appearing/leaving phases are not.
    phases = copy.deepcopy(base)
    phases['role_transitions']['items'] += [
        {'id': 'leave', 'entity': 'entity:foe', 'remove_roles': ['target'], 'add_roles': [], 'evidence_ids': ['c1']},
        {'id': 'arrive', 'entity': 'entity:foe', 'remove_roles': [], 'add_roles': ['hazard'], 'evidence_ids': ['c1']}]
    assert axes(phases)['role_swaps']['value'] == 1
    # Year: the catalog entry's first year; outside the catalog it is null with a reason.
    dated = {'category_states': result['states'], 'catalog': [
        {'work_id': 'w2', 'chronology': {'date_start': '2012', 'certainty': 'documented', 'placement_basis': 'release'}},
        {'work_id': 'w1', 'chronology': {'date_start': '2009-05', 'certainty': 'inferred', 'placement_basis': 'release'}}]}
    year = atlas.axes_for(dated, {'categories': result['tokens']}, base)['year']
    assert year['value'] == 2009 and year['work_id'] == 'w1' and year['estimated'] is True
    assert atlas.axes_for({'category_states': result['states']}, {'categories': result['tokens']}, base)['year']['null_reason'] == 'not in the catalog'
    unknown_auto = copy.deepcopy(base)
    unknown_auto['actions']['items'][0]['automatic'] = None
    assert axes(unknown_auto)['automation']['value'] is None
    no_roles = copy.deepcopy(base)
    no_roles['role_transitions']['items'] = []
    no_check = copy.deepcopy(check)
    for slot in (s for g in no_check['groups'] for s in g['slots'] if s['name'] == 'same_instance_changes'):
        slot['status'] = 'known_absent'
    assert axes(no_roles, no_check)['role_swaps']['value'] == 0
    assert axes(unknown, bad_check)['role_swaps']['value'] is None
    no_input = copy.deepcopy(base)
    no_input['input']['data']['mappings'] = None
    input_check = copy.deepcopy(check)
    for slot in (s for g in input_check['groups'] for s in g['slots'] if s['name'] == 'gameplay_mappings'):
        slot['status'] = 'unknown'
    assert axes(no_input, input_check)['signal_variety']['value'] is None
    print('PASS: synthetic fixed cases')


def test_clusters():
    """Trial 3 fixed cases: groups on original distances, name tokens, isolation."""
    def token_sets(spec):
        return {v: {'Input': set(t)} for v, t in spec.items()}
    # Identical tokens join one group at any cut; a token every variant holds is never a name.
    spec = {'a1': ['common', 'x', 'y'], 'b1': ['common', 'x', 'y'], 'c1': ['common', 'x', 'y'],
            'd1': ['common', 'p', 'q'], 'e1': ['common', 'p', 'q'], 'f1': ['common', 'p', 'q']}
    order = sorted(spec)
    game_list = [v[0] for v in order]
    sets = token_sets(spec)
    matrix = [[atlas.distance(sets[a], sets[b])['distance'] for b in order] for a in order]
    merges = clusters.average_linkage(matrix)
    assert sorted(round(h, 6) for h, _, _, _ in merges) == [0, 0, 0, 0, 0.8]
    groups = clusters.qualifying(clusters.cut(merges, len(order), 0.5), game_list)
    assert sorted(sorted(order[i] for i in g) for g in groups) == [['a1', 'b1', 'c1'], ['d1', 'e1', 'f1']]
    tokens_of = {v: set(t) for v, t in spec.items()}
    games = {v: v[0] for v in order}
    for t in ('common', 'x', 'y', 'p', 'q'):
        clusters.category_of[t] = 'Input'
    # The small fixtures below check the other naming rules; the cap on common tokens is checked on its own.
    cap, clusters.NAME_MAX_OVERALL = clusters.NAME_MAX_OVERALL, 1.0
    # Input and Actions stating the same fact are one aspect: only one of them names a group.
    clusters.category_of.update({'act': 'Actions', 'sig': 'Input'})
    pair = {'a1': ['sig', 'act'], 'b1': ['sig', 'act'], 'c1': ['sig', 'act'], 'd1': [], 'e1': []}
    named_pair, _, _ = clusters.describe({'a1', 'b1', 'c1'}, {'d1', 'e1'}, {k: set(v) for k, v in pair.items()},
                                         {v: v[0] for v in pair})
    assert len(named_pair) == 1
    # Picking up an item (Interactions) and what the item turns into (Resource conversion) are one aspect.
    clusters.category_of.update({'interaction=player|destroy|collectible': 'Interactions',
                                 'conversion={collectible}|consumed=true>state:score': 'Resource conversion'})
    pick = {'a1': ['interaction=player|destroy|collectible', 'conversion={collectible}|consumed=true>state:score'],
            'b1': ['interaction=player|destroy|collectible', 'conversion={collectible}|consumed=true>state:score'],
            'c1': ['interaction=player|destroy|collectible', 'conversion={collectible}|consumed=true>state:score'],
            'd1': [], 'e1': []}
    named_pick, _, _ = clusters.describe({'a1', 'b1', 'c1'}, {'d1', 'e1'}, {k: set(v) for k, v in pick.items()},
                                         {v: v[0] for v in pick})
    assert len(named_pick) == 1
    # The cause of scoring in Scoring and in Interactions is one aspect.
    clusters.category_of.update({'score_trigger=collision': 'Scoring', 'trigger_op=collision|score': 'Interactions'})
    cause = {'a1': ['score_trigger=collision', 'trigger_op=collision|score'], 'b1': ['score_trigger=collision', 'trigger_op=collision|score'],
             'c1': ['score_trigger=collision', 'trigger_op=collision|score'], 'd1': [], 'e1': []}
    named_cause, _, _ = clusters.describe({'a1', 'b1', 'c1'}, {'d1', 'e1'}, {k: set(v) for k, v in cause.items()},
                                          {v: v[0] for v in cause})
    assert len(named_cause) == 1
    # A rule removing the player and a failure termination are one aspect.
    clusters.category_of.update({'interaction=none|destroy|player': 'Interactions',
                                 'termination=run|failure|player_exit': 'Progression'})
    lost = ['interaction=none|destroy|player', 'termination=run|failure|player_exit']
    loss = {'a1': lost, 'b1': lost, 'c1': lost, 'd1': [], 'e1': []}
    named_loss, _, _ = clusters.describe({'a1', 'b1', 'c1'}, {'d1', 'e1'}, {k: set(v) for k, v in loss.items()},
                                         {v: v[0] for v in loss})
    assert len(named_loss) == 1
    clusters.NAME_MAX_OVERALL = cap
    # A token most games hold never names a group, even when the group holds it more often.
    clusters.category_of.update({'wide': 'Scoring', 'rare': 'Progression'})
    wide = {'a1': ['wide', 'rare'], 'b1': ['wide', 'rare'], 'c1': ['wide', 'rare'],
            'd1': ['wide'], 'e1': ['wide'], 'f1': ['wide'], **{'%s1' % g: [] for g in 'ghijkl'}}
    named_wide, _, _ = clusters.describe({'a1', 'b1', 'c1'}, set(wide) - {'a1', 'b1', 'c1'},
                                         {k: set(v) for k, v in wide.items()}, {v: v[0] for v in wide})
    assert [r['token'] for r in named_wide] == ['rare']
    clusters.NAME_MAX_OVERALL = 1.0
    named, common, _ = clusters.describe({'a1', 'b1', 'c1'}, {'d1', 'e1', 'f1'}, tokens_of, games)
    clusters.NAME_MAX_OVERALL = cap
    assert [r['token'] for r in named] == ['x'] and 'common' not in [r['token'] for r in named]
    assert {r['token'] for r in common} == {'common', 'x', 'y'}
    # One game's variants alone never form a group, however close they are.
    game_list = ['g', 'g', 'g', 'h', 'i', 'j']
    assert clusters.qualifying([[0, 1, 2]], game_list) == [] and clusters.qualifying([[0, 3, 4]], game_list)
    # Isolation: identical features give 0; fewer than 3 other games give null.
    same = [[0.0] * 4 for _ in range(4)]
    assert clusters.isolation(['a1', 'b1', 'c1', 'd1'], ['a', 'b', 'c', 'd'], same, 0) == (0, ['b1', 'c1', 'd1'])
    assert clusters.isolation(order, [v[0] for v in order], matrix, 0)[0] == round(0.8 / 3, 6)
    assert clusters.isolation(['a1', 'b1', 'c1'], ['a', 'b', 'c'], [r[:3] for r in matrix[:3]], 0) == (None, [])
    # Cutting is nested: a finer group never spans two coarser groups.
    rng = [[0, .2, .5, .9], [.2, 0, .45, .8], [.5, .45, 0, .7], [.9, .8, .7, 0]]
    m = clusters.average_linkage(rng)
    fine, coarse = clusters.cut(m, 4, .3), clusters.cut(m, 4, .6)
    assert all(any(set(f) <= set(c) for c in coarse) for f in fine)
    print('PASS: trial 3 fixed cases (groups, names, same-game rule, isolation, nesting)')


def test_outputs(data):
    manifest = json.loads((data / 'manifest.json').read_text())
    for name, digest in manifest['outputs_sha256'].items():
        assert hashlib.sha256((data / name).read_bytes()).hexdigest() == digest, name
    variants = json.loads((data / 'variants.json').read_text())['variants']
    features = json.loads((data / 'features.json').read_text())['variants']
    distances = json.loads((data / 'distances.json').read_text())
    neighbours = json.loads((data / 'neighbors.json').read_text())['variants']
    order = distances['order']
    assert order == manifest['order'] == [v['variant_id'] for v in variants if v['comparable']]
    n = len(order)
    m = distances['matrix']
    assert len(m) == n and all(len(row) == n for row in m)
    for i in range(n):
        assert m[i][i] == 0
        for j in range(i + 1, n):
            assert m[i][j] == m[j][i] and m[i][j] is not None and 0 <= m[i][j] <= 1
    for c, tri in distances['categories_upper_triangle'].items():
        assert len(tri) == n * (n - 1) // 2 and all(x is None or 0 <= x <= 1 for x in tri), c
    # Recompute a sample of pairs from features.
    sets = {v: {c: set(features[v]['categories'][c]) for c in CATEGORIES} for v in order}
    for i in range(0, n, 37):
        for j in range(1, n, 53):
            d = atlas.distance(sets[order[i]], sets[order[j]])['distance'] if i != j else 0
            assert abs(round(d, 6) - m[i][j]) < 1e-9
    index = {v: i for i, v in enumerate(order)}
    game = {v['variant_id']: v['game_id'] for v in variants}
    for vid, entry in neighbours.items():
        near = entry['nearest']
        gs = [x['game_id'] for x in near]
        assert len(gs) == len(set(gs)) and game[vid] not in gs and len(near) <= 3
        assert [x['distance'] for x in near] == sorted(x['distance'] for x in near)
        assert all(x['game_id'] == game[vid] for x in entry['same_game'])
        for x in near:
            assert x['distance'] == m[index[vid]][index[x['variant_id']]]
            for r in x['reasons']:
                for t in r['shared']:
                    assert t in features[vid]['categories'][r['category']]
                    assert t in features[x['variant_id']]['categories'][r['category']]
    # Every token carries a JSON Pointer and explicit support, except in the categories that accept the
    # surveyor's inferred judgement (Mechanic tags, author 2026-11-06).
    for vid, f in features.items():
        for c, toks in f['categories'].items():
            for t, sources in toks.items():
                assert sources and all(s['pointer'].startswith('/') and
                                       ('explicit' in s['claim_status'] or c in atlas.INFERRED_ALLOWED)
                                       for s in sources), (vid, t)
    # tokens-1.0: purpose tokens come from the action rows; a surveyor's tag keeps its inferred status.
    tape = features['web-00b9c29b-standard']['categories']
    assert 'purpose=extend' in tape['Purpose'] and 'signal>purpose=hold>extend' in tape['Purpose']
    assert 'tag=obstacle:fall' in tape['Mechanic tags']
    surveyed = features['windows-0-21-extra']['categories']['Mechanic tags']['tag=player:follow']
    assert all(s['claim_status'] == ['inferred'] for s in surveyed)
    # Spatial field tags are game tags too (author 2026-11-06); the theme tags never become tokens.
    tilted = features['web-3f81b079-standard']['categories']['Mechanic tags']
    assert {'tag=field:floors', 'tag=field:bottomless'} <= set(tilted)
    assert all(s['claim_status'] == ['explicit'] for s in tilted['tag=field:bottomless'])
    assert not any(t in ('tag=field:space', 'tag=field:water', 'tag=field:weather')
                   for f in features.values() for t in f['categories'].get('Mechanic tags', {}))
    # tokens-1.1: a purpose restating the action category adds no signal>purpose token (author 2026-11-06);
    # purpose=<value> stays, and a purpose that differs from the category keeps its signal>purpose token.
    rr = features['windows-1a4e316-normal']['categories']
    assert 'signal>action=hold>attack' in rr['Input'] and 'purpose=shoot' in rr['Purpose']
    assert 'signal>purpose=hold>shoot' not in rr['Purpose']
    assert 'signal>purpose=discrete_direction>move' not in rr['Purpose']
    assert 'signal>purpose=hold>erase' in rr['Purpose']
    # tokens-1.2: whole-keyboard signals (author 2026-11-06), explicit and only on the six recorded games.
    game_of = {v['variant_id']: v['game_id'] for v in variants}
    keyed = {game_of[v] for v, f in features.items() if 'key_range=whole_keyboard' in f['categories'].get('Input', {})}
    assert keyed == {'meteorite', 'meteorite-pc6001', 'typingcommand', 'digi10', 'consomaton', 'inf-regex-q'}, keyed
    pac = features['web-5f2086b-standard']['categories']['Purpose']
    assert 'item>purpose=power_up' in pac
    # A game without tags is not compared on Mechanic tags (BOTH_REQUIRED).
    a = {c: set() for c in CATEGORIES}; b = {c: set() for c in CATEGORIES}
    a['Input'] = {'x'}; b['Input'] = {'x'}; a['Mechanic tags'] = {'tag=rule:chain'}
    assert atlas.distance(a, b)['categories']['Mechanic tags'] is None
    # Every excluded variant has a reason; every comparable variant has all categories known.
    for v in variants:
        assert v['comparable'] == (not v['excluded_reasons'])
        if v['comparable']:
            assert set(v['category_states'].values()) <= {'known_present', 'known_absent'}
            assert v['category_states']['Actions'] == 'known_present'
    # A neighbour is close only below close_limit (author 2026-11-05); the three nearest are kept either way.
    nb_doc = json.loads((data / 'neighbors.json').read_text())
    assert nb_doc['close_limit'] == atlas.CLOSE_LIMIT
    for vid, nb in nb_doc['variants'].items():
        for e in nb['nearest']:
            assert e['close'] == (e['distance'] < nb_doc['close_limit']), (vid, e['variant_id'])
    # The player's invulnerability after a miss gives no token (tokens-0.7); Titanion CLASSIC's beam rows stay.
    assert 'transition=-{target}+{}' not in features['windows-0-52-95975914-endless']['categories'].get('Role transitions', {})
    beam = features['windows-0-3-7d1d1cb9-classic']['categories']['Role transitions'].get('transition=-{target}+{}', [])
    assert [s['pointer'] for s in beam] == ['/role_transitions/items/6'], beam
    # A null trigger (continuous per-update processing) gives no trigger_op token (tokens-0.8).
    assert not any(t.startswith('trigger_op=None|') for f in features.values() for c in f['categories'].values() for t in c)
    # Labyracer's enemy spawn grace (rows 4-5) gives no token; its stun/freeze rows (0-1) still do.
    laby = [s['pointer'] for toks in features['web-25a5538b-standard']['categories'].get('Role transitions', {}).values() for s in toks]
    assert '/role_transitions/items/4' not in laby and '/role_transitions/items/5' not in laby, laby
    assert '/role_transitions/items/0' in laby and '/role_transitions/items/1' in laby, laby
    print('PASS: generated data structure (%d comparable variants)' % n)
    layouts_path = data / 'layouts.json'
    if not layouts_path.exists():
        return
    assert manifest['outputs_sha256'].get('layouts.json') == hashlib.sha256(layouts_path.read_bytes()).hexdigest()
    layouts = json.loads(layouts_path.read_text())
    assert set(layouts['variants']) == {v['variant_id'] for v in variants}
    projected = 0
    for vid, p in layouts['variants'].items():
        m = p['mechanics']
        if m['projection_status'] == 'projected':
            projected += 1
            assert vid in order and all(isinstance(m[k], float) and m[k] == m[k] for k in ('x', 'y'))
        else:
            assert m['x'] is None and m['y'] is None
        for axis, value in p['axes'].items():
            r = layouts['axis_ranges'][axis]
            if value['value'] is None:
                assert value.get('null_reason')
            else:
                assert r['min'] <= value['value'] <= r['max'] and value['scope']
        assert next(v for v in variants if v['variant_id'] == vid)['mapped'] == (m['projection_status'] == 'projected')
    assert projected == manifest['counts']['projected']
    print('PASS: layouts (%d projected)' % projected)
    clusters_path = data / 'clusters.json'
    if not clusters_path.exists():
        assert 'clusters' not in manifest and 'isolation' not in layouts['axis_ranges']
        return
    assert manifest['outputs_sha256'].get('clusters.json') == hashlib.sha256(clusters_path.read_bytes()).hexdigest()
    doc = json.loads(clusters_path.read_text())
    assert doc['clusters_version'] == manifest['clusters_version'] and doc['feature_version'] == manifest['feature_version']
    previous = None
    for level in doc['levels']:
        seen = set()
        for c in level['clusters']:
            assert not seen & set(c['members']), 'a variant in two groups of one level'
            seen |= set(c['members'])
            assert c['size_games'] == len({game[v] for v in c['members']}) >= doc['method']['min_games']
            assert c['representative'] in c['members'] and len(c['name_tokens']) <= 3
            for r in c['name_tokens']:
                held = [v for v in c['members'] if r['token'] in features[v]['categories'][r['category']]]
                assert len(held) == r['variants_in'] and r['share_in'] > r['share_out']
                assert r['share_all'] < doc['method'].get('name_max_overall', 1)
        unclustered = {x['variant_id'] for x in level['unclustered']}
        assert not seen & unclustered and seen | unclustered == set(order)
        if previous:  # every finer group sits inside one coarser group
            for c in previous['clusters']:
                assert c['parent'] is None or set(c['members']) <= set(
                    next(x for x in level['clusters'] if x['id'] == c['parent'])['members'])
        previous = level
    # Axes after the 2026-10-23 review: rule_count removed, role_swaps and year added, isolation kept.
    assert set(layouts['axes']) == {'signal_variety', 'automation', 'role_swaps', 'year', 'isolation'}
    for vid, p in layouts['variants'].items():
        assert 'rule_count' not in p['axes'] and 'role_transformation_types' not in p['axes']
        v = next(x for x in variants if x['variant_id'] == vid)
        assert (p['axes']['year']['value'] is None) == (not any((c.get('chronology') or {}).get('date_start')
                                                                for c in v['catalog']))
        if vid in index:
            swaps = [t for t in features[vid]['categories']['Role transitions']
                     if t.startswith('transition=-{') and not t.startswith('transition=-{}') and not t.endswith('+{}')]
            assert p['axes']['role_swaps']['value'] == len(swaps)
    assert 'extra_axes' in manifest and 'trial_axes' not in manifest
    print('PASS: clusters (%s)' % ', '.join('%s %d' % (l['id'], len(l['clusters'])) for l in doc['levels']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', type=Path, default=project / 'docs/data/atlas')
    args = parser.parse_args()
    test_cases()
    test_clusters()
    test_outputs(args.data)
