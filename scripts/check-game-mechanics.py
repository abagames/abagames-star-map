#!/usr/bin/env python3
"""Read-only mechanics 0.1 validation. Python standard library; no network.

Supports exactly the JSON Schema keywords used by the shipped schema. Unknown
validation keywords fail closed, rather than silently skipping validation.
"""
import argparse
import base64
import copy
import csv
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MECHANICS = ROOT / 'games/mechanics'
VOCABULARY = json.loads((MECHANICS / 'vocabulary.json').read_text())
STATE_VOCABULARIES = VOCABULARY['state_values_by_version']
# Values added after 0.2, keyed by the version that introduced them.
ADDED_VALUES = VOCABULARY.get('values_added_by_version', {})
ROUTES = {
    'entity': '/entities/items', 'action': '/actions/items',
    'state': '/state_variables/items', 'interaction': '/interactions/data/items',
    'conversion': '/conversions/items', 'relation': '/causal_relations/items',
    'event': '/scoring/data/events', 'rule': ['/progression/data/advancement_conditions',
        '/progression/data/difficulty_changes', '/termination/data/conditions'],
    'device': '/input/data/devices', 'signal': '/input/data/signals',
    'mapping': '/input/data/mappings', 'role_transition': '/role_transitions/items',
    'object_relationship': '/interactions/data/object_relationships',
    'modifier': '/scoring/data/modifiers', 'pattern': '/derived_patterns/items',
    'control': '/game/data/control/controllers',
    'random_process': '/progression/data/random_processes',
}
SECTIONS = ['game', 'input', 'actions', 'entities', 'role_transitions',
    'interactions', 'state_variables', 'conversions', 'causal_relations', 'space',
    'time', 'progression', 'termination', 'scoring', 'hardware_affordances',
    'derived_patterns', 'evidence']
KEYWORDS = {'$schema', '$id', 'title', '$defs', '$ref', 'type', 'enum', 'const',
    'properties', 'required', 'additionalProperties', 'items', 'anyOf',
    'minimum', 'maximum', 'pattern', 'format'}


def pointer(data, path):
    if path == '':
        return data
    if not isinstance(path, str) or not path.startswith('/') or re.search(r'~(?![01])', path):
        raise ValueError('invalid JSON Pointer')
    for part in path[1:].split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        if isinstance(data, list):
            if not re.fullmatch(r'0|[1-9][0-9]*', part):
                raise ValueError('invalid array index')
            data = data[int(part)]
        else:
            data = data[part]
    return data


def walk(data, path=''):
    yield path, data
    if isinstance(data, dict):
        for k, v in data.items():
            yield from walk(v, path + '/' + k.replace('~', '~0').replace('/', '~1'))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            yield from walk(v, path + '/' + str(i))


def type_matches(value, kind):
    return {'null': value is None, 'object': isinstance(value, dict),
        'array': isinstance(value, list), 'string': isinstance(value, str),
        'boolean': isinstance(value, bool),
        'integer': isinstance(value, (int, float)) and not isinstance(value, bool)
            and float(value).is_integer(),
        'number': isinstance(value, (int, float)) and not isinstance(value, bool)}[kind]


def json_equal(left, right):
    if isinstance(left, bool) != isinstance(right, bool):
        return False
    return left == right


def schema_errors(value, spec, root, path=''):
    if '$ref' in spec:
        return schema_errors(value, pointer(root, spec['$ref'][1:]), root, path)
    errors = []
    if 'anyOf' in spec:
        if not any(not schema_errors(value, s, root, path) for s in spec['anyOf']):
            errors.append(path + ': no anyOf branch matches')
        return errors
    if 'type' in spec:
        kinds = spec['type'] if isinstance(spec['type'], list) else [spec['type']]
        if not any(type_matches(value, k) for k in kinds):
            return [path + ': wrong type; expected ' + str(kinds)]
    # JSON equality must distinguish true from 1.
    if 'enum' in spec and not any(json_equal(value, x) for x in spec['enum']):
        errors.append(path + ': invalid enum value')
    if 'const' in spec and not json_equal(value, spec['const']):
        errors.append(path + ': wrong const')
    if isinstance(value, str):
        if 'pattern' in spec and not re.search(spec['pattern'], value):
            errors.append(path + ': pattern mismatch')
        if spec.get('format') == 'date':
            try:
                if datetime.date.fromisoformat(value).isoformat() != value:
                    raise ValueError()
            except ValueError:
                errors.append(path + ': invalid ISO date')
    if isinstance(value, (float, int)) and not isinstance(value, bool):
        for key, fail in [('minimum', lambda a, b: a < b), ('maximum', lambda a, b: a > b)]:
            if key in spec and fail(value, spec[key]):
                errors.append(path + ': violates ' + key)
    if isinstance(value, dict):
        for key in spec.get('required', []):
            if key not in value:
                errors.append(path + ': missing ' + key)
        props = spec.get('properties', {})
        for key, item in value.items():
            target = props.get(key, spec.get('additionalProperties', True))
            if target is False:
                errors.append(path + ': unexpected ' + key)
            elif isinstance(target, dict):
                errors += schema_errors(item, target, root, path + '/' + key)
    if isinstance(value, list) and 'items' in spec:
        for i, item in enumerate(value):
            errors += schema_errors(item, spec['items'], root, path + '/' + str(i))
    return errors


def check_schema(spec):
    """Only visit schema objects, not property-name maps or enum data."""
    extra = set(spec) - KEYWORDS
    if extra:
        raise ValueError('unsupported schema keywords: ' + str(extra))
    for field in ['properties', '$defs']:
        for child in spec.get(field, {}).values():
            check_schema(child)
    for field in ['items', 'additionalProperties']:
        if isinstance(spec.get(field), dict):
            check_schema(spec[field])
    for child in spec.get('anyOf', []):
        check_schema(child)


def validate(data, schema, registry=None, check_files=True):
    errors = schema_errors(data, schema, schema)
    if errors:
        return errors
    def fail(path, message):
        errors.append(path + ': ' + message)
    for index, state in enumerate(data['state_variables']['items'] or []):
        category = state.get('category')
        if category is not None and category not in STATE_VOCABULARIES[data['vocabulary_version']]:
            fail('/state_variables/items/' + str(index) + '/category',
                 'category unavailable in declared vocabulary version')
    declared = tuple(int(x) for x in data['vocabulary_version'].split('.'))
    later = {kind: {v for ver, kinds in ADDED_VALUES.items()
                    if tuple(int(x) for x in ver.split('.')) > declared for v in kinds.get(kind, [])}
             for kind in ('role', 'object_relation', 'modifier', 'value_type', 'trigger')}
    used = []
    for i, e in enumerate(data['entities']['items'] or []):
        used += [('/entities/items/%d/roles' % i, 'role', r) for r in e.get('roles') or []]
    for i, t in enumerate(data['role_transitions']['items'] or []):
        used += [('/role_transitions/items/%d' % i, 'role', r)
                 for r in (t.get('add_roles') or []) + (t.get('remove_roles') or [])]
    for i, o in enumerate(data['interactions']['data']['object_relationships'] or []):
        used.append(('/interactions/data/object_relationships/%d/relation' % i, 'object_relation', o.get('relation')))
    for i, m in enumerate(data['scoring']['data']['modifiers'] or []):
        used.append(('/scoring/data/modifiers/%d/category' % i, 'modifier', m.get('category')))
    for i, s in enumerate(data['state_variables']['items'] or []):
        used.append(('/state_variables/items/%d/value_type' % i, 'value_type', s.get('value_type')))
    def triggers(node, path):
        if isinstance(node, dict):
            for key, value in node.items():
                if key == 'trigger' and isinstance(value, dict) and 'category' in value:
                    used.append((path + '/trigger/category', 'trigger', value.get('category')))
                triggers(value, path + '/' + key)
        elif isinstance(node, list):
            for i, value in enumerate(node):
                triggers(value, path + '/' + str(i))
    triggers(data, '')
    for path, kind, value in used:
        if value in later[kind]:
            fail(path, 'value unavailable in declared vocabulary version')
    # Vocabulary 0.6 (author 2026-11-06): action/interaction purpose and game mechanic_tags exist only from 0.6.
    new_fields = [('/actions/items/%d/purpose' % i, a.get('purpose')) for i, a in enumerate(data['actions']['items'] or [])]
    new_fields += [('/interactions/data/items/%d/purpose' % i, x.get('purpose'))
                   for i, x in enumerate(data['interactions']['data']['items'] or [])]
    game_data = data['game']['data'] or {}
    new_fields.append(('/game/data/mechanic_tags', game_data.get('mechanic_tags')))
    new_fields += [('/input/data/signals/%d/key_range' % i, s.get('key_range'))
                   for i, s in enumerate(data['input']['data'].get('signals') or [])]
    for path, value in new_fields:
        if value is None:
            continue
        if declared < (0, 6):
            fail(path, 'field unavailable in declared vocabulary version')
        elif path.endswith('/key_range'):
            continue
        elif not value and not path.endswith('/mechanic_tags'):
            fail(path, 'purpose must list at least one value')
        elif len(set(map(json.dumps, value))) != len(value):
            fail(path, 'duplicate value')
    def resolve(path, document=data):
        try:
            return pointer(document, path)
        except (KeyError, ValueError, IndexError, TypeError):
            fail(path, 'unresolved pointer')
            return None
    refs, all_ids = {}, set()
    for kind, route in ROUTES.items():
        for route in route if isinstance(route, list) else [route]:
            try:
                values = pointer(data, route)
            except (KeyError, ValueError, IndexError, TypeError):
                continue
            for item in values or []:
                ident = item['id']
                if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', ident):
                    fail(route, 'invalid id ' + ident)
                if ident in all_ids:
                    fail(route, 'duplicate variant-local id ' + ident)
                all_ids.add(ident)
                refs[kind + ':' + ident] = item
    for item in data['hardware_affordances']['items'] or []:
        if item['id'] in all_ids:
            fail('/hardware_affordances/items', 'duplicate variant-local id')
        all_ids.add(item['id'])
    claims = {x['id']: x for x in data['evidence']['items'] or []}
    sources = {x['id']: x for x in data['sources']}
    for route, items in [('/evidence/items', data['evidence']['items'] or []), ('/sources', data['sources'])]:
        ids = [x['id'] for x in items]
        if len(set(ids)) != len(ids):
            fail(route, 'duplicate id')
        for ident in ids:
            if ident in all_ids:
                fail(route, 'id collides with rule/entity id ' + ident)
            all_ids.add(ident)
    for path, value in walk(data):
        if isinstance(value, str) and re.match(r'^(?:' + '|'.join(ROUTES) + r'):', value):
            # Only typed reference fields, never descriptive free text.
            parts = path.split('/')
            parent = parts[-2] if parts[-1].isdigit() else parts[-1]
            if parent in ['refs','signal_ids','action_ids','entity_refs','target_refs',
                    'controlled_entities','describes','basis','before','after'] or parts[-1] in [
                    'target','source','actor','entity','owner','subject','object','ref',
                    'device_id','part_of','reverse_conversion_id']:
                if value not in refs:
                    fail(path, 'missing typed reference ' + value)
                expected = {'actor':'entity','entity':'entity','owner':'entity',
                    'subject':'entity','object':'entity','device_id':'device','part_of':'device',
                    'reverse_conversion_id':'conversion','signal_ids':'signal',
                    'action_ids':'action','entity_refs':'entity','controlled_entities':'entity'}.get(parent)
                if expected and not value.startswith(expected + ':'):
                    fail(path, 'wrong reference type; expected ' + expected)
                if parent == 'ref' and value.split(':')[0] not in ['entity','state']:
                    fail(path, 'conversion quantity must reference entity/state')
        if not isinstance(value, dict):
            continue
        for eid in value.get('evidence_ids', []):
            if eid not in claims:
                fail(path, 'missing evidence ' + eid)
        # Individual records are independently usable; section-level citations
        # cannot stand in for a record's citations.
        if 'id' in value and value['id'] in [r.get('id') for r in refs.values()]:
            if not value.get('evidence_ids'):
                fail(path, 'record lacks evidence')
            for eid in value.get('evidence_ids', []):
                claim = claims.get(eid)
                if claim and not any(path == t or path.startswith(t + '/') or t.startswith(path + '/') for t in claim['targets']):
                    fail(path, 'evidence target does not overlap cited record: ' + eid)
        if 'source_id' in value and value['source_id'] not in sources:
            fail(path, 'unknown source id')
        if value.get('classification_status') == 'pending':
            if not value.get('proposed_value') or not value.get('classification_reason'):
                fail(path, 'pending classification requires proposal and reason')
            classification = next((k for k in ['category','pattern','feature','relation','roles'] if k in value), None)
            if classification and value[classification] is not None:
                fail(path, 'pending classification must be null')
        if 'field_coverage' in value:
            body = value.get('data', value.get('items'))
            for rel, status in value['field_coverage'].items():
                sub = resolve(rel, body)
                if status in ['unknown','not_investigated'] and sub is not None:
                    # A placeholder object with all classification values null is
                    # allowed (the proposal's scoring example).
                    if not isinstance(sub, dict) or any(sub.get(k) is not None for k in ['category','basis']):
                        fail(path, 'unknown field has an asserted value: ' + rel)
        if 'effects' in value:
            for effect in value['effects'] or []:
                op, target = effect['operation'], effect['target'].split(':')[0]
                if op in ['score','damage','modify_state','consume_resource'] and target != 'state':
                    fail(path, 'state effect points to ' + target)
                if op in ['destroy','spawn','attach','detach','absorb','reflect','transform'] and target != 'entity':
                    fail(path, 'entity effect points to ' + target)
                if op in ['score','damage','modify_state','consume_resource','move'] and effect['value'] is not None and 'value_mode' not in effect:
                    fail(path, 'quantity effect lacks value_mode')
    for name in SECTIONS:
        section = data[name]
        body = section.get('data', section.get('items'))
        cov = section['coverage']
        if cov in ['partial','unknown','not_investigated','not_applicable'] and not section['gaps']:
            fail('/' + name, 'coverage requires gap/reason')
        if cov in ['unknown','not_investigated'] and body is not None:
            fail('/' + name, 'unknown collection/body must be null')
        if cov == 'confirmed' and body is None:
            fail('/' + name, 'confirmed body cannot be null')
        if cov in ['confirmed','partial','not_applicable'] and name != 'evidence' and not section['evidence_ids']:
            fail('/' + name, 'surveyed section lacks evidence')
        if name != 'evidence' and cov in ['confirmed','partial','not_applicable']:
            prefix = '/' + name + ('/data' if 'data' in section else '/items')
            for p, v in walk(body, prefix):
                # Unknown/null fields do not make factual assertions. Every
                # nonempty scalar and known-empty collection needs a target.
                if isinstance(v, dict) or (isinstance(v, list) and v):
                    continue
                if v is None or p.endswith('/evidence_ids') or '/evidence_ids/' in p or '/notes' in p:
                    continue
                if not any(p == t or p.startswith(t + '/') for c in claims.values() for t in c['targets']):
                    fail(p, 'asserted value/absence lacks claim target')
    for ident, claim in claims.items():
        path = '/evidence/' + ident
        if not claim['targets']:
            fail(path, 'claim lacks targets')
        for target in claim['targets']:
            resolve(target)
        for other in claim['conflicts_with']:
            if other not in claims:
                fail(path, 'missing conflict claim')
        if claim['status'] in ['explicit','inferred'] and not claim['references']:
            fail(path, 'explicit/inferred claim needs source')
        if claim['status'] in ['explicit','inferred'] and claim['references'] and all(
                sources.get(r['source_id'],{}).get('type')=='secondary_source' for r in claim['references']):
            fail(path, 'secondary sources alone cannot establish a rule')
        if claim['status'] == 'inferred' and not (claim['reasoning'] or '').strip():
            fail(path, 'inferred claim needs reasoning')
        if claim['status'] == 'uncertain' and not claim['references']:
            if not any(data[n]['gaps'] for n in SECTIONS):
                fail(path, 'uncertain claim needs a gap')
    for pattern in data['derived_patterns']['items'] or []:
        if not pattern['basis'] or not pattern['reasoning']:
            fail('/derived_patterns', 'pattern needs basis and reasoning')
        if not any(claims.get(eid, {}).get('status') == 'inferred' for eid in pattern['evidence_ids']):
            fail('/derived_patterns', 'pattern needs inferred claim')
    for state in data['state_variables']['items'] or []:
        path = '/state/' + state['id']
        kind, initial = state['value_type'], state['initial']
        domain = state.get('domain', {})
        if kind in ['integer','number','boolean'] and initial is not None and not type_matches(initial, kind):
            fail(path, 'initial mismatches value_type')
        if kind == 'enum':
            if not domain.get('allowed_values'):
                fail(path, 'enum needs allowed_values')
            elif initial is not None and not any(json_equal(initial, x) for x in domain['allowed_values']):
                fail(path, 'initial outside domain')
        if kind == 'set':
            element_type = domain.get('element_type')
            if element_type not in ['integer','number','boolean','enum']:
                fail(path, 'set needs scalar element_type')
            if initial is not None and (not isinstance(initial, list) or any(
                    json_equal(x, y) for i, x in enumerate(initial) for y in initial[i+1:])):
                fail(path, 'set initial must be unique array')
            elif initial is not None and element_type in ['integer','number','boolean'] and any(not type_matches(x, element_type) for x in initial):
                fail(path, 'set element type mismatch')
            if element_type == 'enum' and not domain.get('allowed_values'):
                fail(path, 'enum set needs allowed_values')
            if isinstance(initial,list) and 'allowed_values' in domain and any(not any(json_equal(x,y) for y in domain['allowed_values']) for x in initial):
                fail(path, 'set value outside domain')
        if kind == 'sequence':
            element_type = domain.get('element_type')
            if element_type not in ['integer','number','boolean','enum','vector']:
                fail(path, 'sequence needs element_type')
            if element_type == 'vector':
                components = domain.get('components', [])
                if not components or len({x['name'] for x in components}) != len(components):
                    fail(path, 'vector sequence needs unique components')
            if element_type == 'enum' and not domain.get('allowed_values'):
                fail(path, 'enum sequence needs allowed_values')
            if initial is not None and not isinstance(initial, list):
                fail(path, 'sequence initial must be array')
            elif initial is not None and element_type in ['integer','number','boolean'] and any(not type_matches(x, element_type) for x in initial):
                fail(path, 'sequence element type mismatch')
        if kind == 'vector':
            components = domain.get('components', [])
            if not components or len({x['name'] for x in components}) != len(components):
                fail(path, 'vector needs unique components')
        if kind == 'vector' and initial is not None:
            if not isinstance(initial, dict):
                fail(path, 'vector initial must be object')
            else:
                components = domain.get('components', [])
                if set(initial) != {x['name'] for x in components}:
                    fail(path, 'vector component mismatch')
                for component in components:
                    val = initial.get(component['name'])
                    if val is not None and component['value_type'] in ['integer','number','boolean'] and not type_matches(val,component['value_type']):
                        fail(path, 'vector value type mismatch')
                    if isinstance(val,(int,float)) and not isinstance(val,bool):
                        clo,chi=component['minimum'],component['maximum']
                        if (clo is not None and val<clo) or (chi is not None and val>chi):
                            fail(path, 'vector value outside bounds')
        lo, hi = state['minimum'], state['maximum']
        if lo is not None and hi is not None and lo > hi:
            fail(path, 'inverted bounds')
        if isinstance(initial, (int,float)) and not isinstance(initial,bool):
            if (lo is not None and initial < lo) or (hi is not None and initial > hi):
                fail(path, 'initial outside bounds')
        if state['scope'] == 'entity' and state['owner'] is None:
            fail(path, 'entity scope needs owner')
    for source in sources.values():
        if not (source.get('url') or source.get('local_path')):
            fail('/sources', 'source has no locator')
        if source['type'] == 'source_code' and not (source.get('revision') or source.get('artifact_hash')):
            fail('/sources', 'source_code needs revision or hash')
        if source['type'] == 'source_code' and source.get('revision') and not re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})',source['revision']):
            fail('/sources', 'source_code revision must be full commit hash')
        if source.get('artifact_hash') and not re.fullmatch(r'sha256:[0-9a-f]{64}',source['artifact_hash']):
            fail('/sources', 'artifact_hash must name SHA-256 bytes')
        if check_files and source.get('local_path'):
            local = (ROOT/source['local_path']).resolve()
            if not local.is_relative_to(ROOT) or not local.is_file():
                fail('/sources', 'missing/unsafe local source path')
    target=data['survey_scope']['target']
    code_sources=[s for s in sources.values() if s['type']=='source_code']
    if data['record_kind']=='researched' and code_sources and not any(
            (target.get('revision') and target['revision']==s.get('revision')) or
            (target.get('artifact_hash') and target['artifact_hash']==s.get('artifact_hash'))
            for s in code_sources):
        fail('/survey_scope/target', 'target revision/hash has no matching code source')
    if registry is not None:
        work = next((w for w in registry['works'] if w['game_id'] == data['game_id']), None)
        if not work or data['variant_id'] not in [v['variant_id'] for v in work['variants']]:
            fail('/game_id', 'record absent from identity registry')
        elif data['catalog_work_ids'] != work['catalog_work_ids']:
            fail('/catalog_work_ids', 'catalog ids disagree with registry')
        for vid in data['game']['data']['variants']:
            if not work or vid not in [v['variant_id'] for v in work['variants']]:
                fail('/game/data/variants', 'unknown same-work variant')
        if work and work['record_kind'] != data['record_kind']:
            fail('/record_kind', 'synthetic/researched registry mismatch')
    return errors


def vocabulary_01_base(record):
    """The old-vocabulary cases need a 0.1 record; strip the 0.6 fields the base record gained."""
    base = copy.deepcopy(record)
    base['vocabulary_version'] = '0.1'
    removed = set()
    for i, a in enumerate(base['actions']['items']):
        if a.pop('purpose', None) is not None:
            removed.add('/actions/items/%d/purpose' % i)
    for i, x in enumerate(base['interactions']['data']['items'] or []):
        if x.pop('purpose', None) is not None:
            removed.add('/interactions/data/items/%d/purpose' % i)
    game_data = base['game']['data']
    for i in range(len(game_data.pop('mechanic_tags', None) or [])):
        removed.add('/game/data/mechanic_tags/%d' % i)
    dropped = set()
    for claim in base['evidence']['items']:
        claim['targets'] = [t for t in claim['targets'] if t not in removed]
        if not claim['targets']:
            dropped.add(claim['id'])
    base['evidence']['items'] = [c for c in base['evidence']['items'] if c['id'] not in dropped]
    def strip(node):
        if isinstance(node, dict):
            if isinstance(node.get('evidence_ids'), list):
                node['evidence_ids'] = [e for e in node['evidence_ids'] if e not in dropped]
            for value in node.values():
                strip(value)
        elif isinstance(node, list):
            for value in node:
                strip(value)
    strip(base)
    base['sources'] = [s for s in base['sources']
                       if any(r['source_id'] == s['id'] for c in base['evidence']['items'] for r in c['references'])]
    return base


def self_test(schema, records, registry):
    """Mutations model data corruption, not mechanically mirrored fixtures."""
    base = vocabulary_01_base(next(x for x in records if x['game_id'] == 'paku-paku'))
    cases = []
    def add(name, edit):
        obj = copy.deepcopy(base); edit(obj); cases.append((name,obj))
    add('dangling action',lambda d:d['input']['data']['mappings'][0]['action_ids'].append('action:missing'))
    add('wrong reference type',lambda d:d['input']['data']['signals'][0].update(device_id='entity:player'))
    add('missing evidence',lambda d:d['actions']['items'][0].update(evidence_ids=['absent']))
    add('broken pointer',lambda d:d['evidence']['items'][0]['targets'].append('/nothing'))
    add('inference without reasoning',lambda d:d['evidence']['items'][0].update(status='inferred',reasoning=None))
    add('unknown is not empty',lambda d:d['conversions'].update(coverage='not_investigated',items=[],gaps=['未調査']))
    add('false is not number',lambda d:d['state_variables']['items'][0].update(initial=False))
    add('null not unknown string',lambda d:d['state_variables']['items'][0].update(minimum='unknown'))
    add('duplicate id',lambda d:d['entities']['items'].append(copy.deepcopy(d['entities']['items'][0])))
    add('invalid date',lambda d:d.update(surveyed_at='2026-02-30'))
    add('wrong version',lambda d:d.update(schema_version='0.2'))
    add('synthetic contamination',lambda d:d.update(record_kind='synthetic_example'))
    add('cross-variant ref',lambda d:d['game']['data']['variants'].append('rr-ika'))
    add('uncited record',lambda d:d['actions']['items'][0].update(evidence_ids=[]))
    add('unrelated evidence',lambda d:d['actions']['items'][0].update(evidence_ids=[d['entities']['items'][0]['evidence_ids'][0]]))
    add('uninformed enum',lambda d:d['actions']['items'][0].update(category='game-specific-magic'))
    add('new category in old vocabulary',lambda d:d['state_variables']['items'][0].update(category='orientation'))
    add('unknown vocabulary version',lambda d:d.update(vocabulary_version='9.9'))
    add('new role in old vocabulary',lambda d:d['entities']['items'][0].update(roles=['source']))
    add('new value_type in old vocabulary',lambda d:d['state_variables']['items'][0].update(
        value_type='sequence',domain={'element_type':'integer'},initial=None,minimum=None,maximum=None,bounded=None))
    for name, obj in cases:
        if not validate(obj,schema,registry):
            raise ValueError('negative test unexpectedly passed: '+name)
    # Exercise less common typed states without pretending these test values
    # are observed mechanics. The mutated records never leave memory.
    positives=[]
    for kind, domain, initial in [
            ('enum', {'allowed_values':['a','b']}, 'a'),
            ('set', {'element_type':'integer'}, [1,2]),
            ('vector', {'components':[{'name':'x','value_type':'number','unit':'cell','minimum':0,'maximum':2}]}, {'x':1})]:
        obj=copy.deepcopy(base)
        obj['state_variables']['items'][0].update(value_type=kind,domain=domain,initial=initial,minimum=None,maximum=None,bounded=None)
        if validate(obj,schema,registry):
            raise ValueError('valid typed state rejected: '+kind)
        positives.append(obj)
    for name, obj, change in [
            ('enum outside domain',positives[0],{'initial':'c'}),
            ('set duplicate',positives[1],{'initial':[1,1]}),
            ('set wrong type',positives[1],{'initial':[False]}),
            ('vector missing component',positives[2],{'initial':{}}),
            ('vector outside bounds',positives[2],{'initial':{'x':3}})]:
        obj=copy.deepcopy(obj);obj['state_variables']['items'][0].update(change)
        if not validate(obj,schema,registry):
            raise ValueError('negative typed test unexpectedly passed: '+name)
        cases.append((name,obj))
    for obj in records:
        if validate(obj,schema,registry):
            raise ValueError('positive record failed')
    for category in ['orientation', 'mode', 'level', 'configuration']:
        obj = copy.deepcopy(base)
        obj['vocabulary_version'] = '0.2'
        obj['state_variables']['items'][0]['category'] = category
        if validate(obj, schema, registry):
            raise ValueError('valid vocabulary 0.2 category rejected: ' + category)
    obj = copy.deepcopy(base)
    obj['vocabulary_version'] = '0.3'
    obj['entities']['items'][0]['roles'] = ['source']
    obj['state_variables']['items'][0].update(
        category='load', value_type='sequence', initial=[{'x': 1}], minimum=None, maximum=None, bounded=None,
        domain={'element_type': 'vector', 'components': [{'name': 'x', 'value_type': 'number', 'unit': None, 'minimum': None, 'maximum': None}]})
    if validate(obj, schema, registry):
        raise ValueError('valid vocabulary 0.3 values rejected')
    for name, change in [('sequence without element type', {'domain': {}}),
                         ('sequence initial not array', {'initial': {'x': 1}})]:
        bad = copy.deepcopy(obj)
        bad['state_variables']['items'][0].update(change)
        if not validate(bad, schema, registry):
            raise ValueError('negative typed test unexpectedly passed: ' + name)
    obj = copy.deepcopy(base)
    events = obj['scoring']['data']['events']
    if events:
        obj['vocabulary_version'] = '0.4'
        events[0]['trigger']['category'] = 'periodic'
        if validate(obj, schema, registry):
            raise ValueError('valid vocabulary 0.4 trigger rejected')
        obj['vocabulary_version'] = '0.3'
        if not validate(obj, schema, registry):
            raise ValueError('periodic trigger accepted under vocabulary 0.3')
    else:
        raise ValueError('self-test base has no scoring event')
    obj = copy.deepcopy(base)
    obj['vocabulary_version'] = '0.5'
    obj['state_variables']['items'][0]['category'] = 'distance'
    if validate(obj, schema, registry):
        raise ValueError('valid vocabulary 0.5 state category rejected')
    obj['vocabulary_version'] = '0.4'
    if not validate(obj, schema, registry):
        raise ValueError('distance state category accepted under vocabulary 0.4')
    obj = copy.deepcopy(base)
    obj['vocabulary_version'] = '0.6'
    obj['actions']['items'][0]['purpose'] = ['extend']
    claim = obj['evidence']['items'][0]
    claim['targets'] = claim['targets'] + ['/actions/items/0/purpose']
    if validate(obj, schema, registry):
        raise ValueError('valid vocabulary 0.6 purpose rejected: ' + str(validate(obj, schema, registry)[:3]))
    keyed = copy.deepcopy(obj)
    keyed['input']['data']['signals'][0]['key_range'] = 'whole_keyboard'
    if validate(keyed, schema, registry):
        raise ValueError('valid vocabulary 0.6 key_range rejected: ' + str(validate(keyed, schema, registry)[:3]))
    for name, change in [('purpose under 0.5', lambda d: d.update(vocabulary_version='0.5')),
                         ('empty purpose', lambda d: d['actions']['items'][0].update(purpose=[])),
                         ('duplicate purpose', lambda d: d['actions']['items'][0].update(purpose=['extend', 'extend'])),
                         ('unknown purpose', lambda d: d['actions']['items'][0].update(purpose=['stretch'])),
                         ('key range under 0.5', lambda d: (d.update(vocabulary_version='0.5'),
                                                             d['input']['data']['signals'][0].update(key_range='whole_keyboard'))),
                         ('unknown key range', lambda d: d['input']['data']['signals'][0].update(key_range='half_keyboard')),
                         ('unknown mechanic tag', lambda d: d['game']['data'].update(
                             mechanic_tags=[{'tag': 'field:space', 'basis': 'survey', 'evidence_ids': []}]))]:
        bad = copy.deepcopy(obj)
        change(bad)
        if not validate(bad, schema, registry):
            raise ValueError('negative vocabulary 0.6 test unexpectedly passed: ' + name)
    print('self-test: '+str(len(cases))+' corruptions rejected; '+str(len(records))+' valid records and 3 typed states accepted')


def load(path):
    def reject(value):
        raise ValueError('non-finite JSON number: ' + value)
    def pairs(values):
        result = {}
        for key, value in values:
            if key in result:
                raise ValueError('duplicate JSON key: ' + key)
            result[key] = value
        return result
    return json.loads(Path(path).read_text(), parse_constant=reject, object_pairs_hook=pairs)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths',nargs='*',type=Path)
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    schema=load(MECHANICS/'schema.json');check_schema(schema)
    registry=load(MECHANICS/'registry.json')
    rows=list(csv.DictReader((ROOT/'sources/game-chronology-placement.csv').open()))
    catalog_ids={r['work_id'] for r in rows}
    game_ids=set(); variant_ids=set(); errors=[]; registered=[]
    for work in registry['works']:
        if work['game_id'] in game_ids:
            errors.append('registry: duplicate game_id')
        game_ids.add(work['game_id'])
        for wid in work['catalog_work_ids']:
            if wid not in catalog_ids:
                errors.append('registry: unknown catalog work_id '+wid)
        for variant in work['variants']:
            vid=variant['variant_id']
            if vid in variant_ids:
                errors.append('registry: duplicate variant_id')
            variant_ids.add(vid)
            path=MECHANICS/work['game_id']/(vid+'.json')
            if not path.is_file():
                errors.append('registry: missing record '+str(path))
            registered.append(path)
    discovered=set(MECHANICS.glob('*/*.json'))
    if discovered != set(registered):
        errors.append('registry: unregistered files or missing files')
    paths=args.paths or registered
    records=[]
    for path in paths:
        record=load(path);records.append(record)
        errors += [str(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)+': '+e for e in validate(record,schema,registry)]
        if path.parent.name != record['game_id'] or path.stem != record['variant_id']:
            errors.append(str(path)+': path does not match identity')
    snapshot=load(ROOT/'sources/mechanics-evidence.json')
    file_keys=set()
    for f in snapshot['files']:
        key=(f['source_id'],f['path'])
        if key in file_keys or f['source_id'] not in snapshot['inputs']:
            errors.append('cache: duplicate/unknown source file')
        file_keys.add(key)
        raw=base64.b64decode(f['bytes_base64'],validate=True)
        if hashlib.sha256(raw).hexdigest()!=f['sha256']:
            errors.append('cache: hash mismatch '+f['path'])
    # The broad survey stores pinned files individually, compressed losslessly.
    # Verify every referenced file; acquisition alone never certifies its meaning.
    survey_path = 'sources/mechanics-stage1-survey.json'
    import gzip
    survey_files = {s['source_id']: s for s in load(ROOT/survey_path)['sources']}
    for d in records:
        for source in d['sources']:
            if source.get('local_path') != survey_path:
                continue
            cached = survey_files.get(source['id'])
            if cached is None:
                errors.append(d['variant_id']+': survey has no source '+source['id'])
                continue
            raw = gzip.decompress(base64.b64decode(cached['payload_base64'], validate=True))
            if cached['payload_encoding'] != 'gzip+base64' or len(raw) != cached['byte_count'] or hashlib.sha256(raw).hexdigest() != cached['sha256']:
                errors.append(d['variant_id']+': survey source bytes disagree')
            if source.get('revision') != cached['revision'] or source.get('url') != cached['url']:
                errors.append(d['variant_id']+': source identity disagrees with survey')
        for claim in d['evidence']['items'] or []:
            for reference in claim['references']:
                source = next((s for s in d['sources'] if s['id'] == reference['source_id']), None)
                if source and source.get('local_path') == survey_path:
                    cached = survey_files.get(source['id'])
                    if cached and not (reference['location'] == cached['path'] or reference['location'].startswith(cached['path']+':')):
                        errors.append(d['variant_id']+': survey has no referenced location '+reference['location'])
    # Locations are file paths followed by line/function/heading detail.
    for d in records:
        for source in d['sources']:
            if source['id'] in snapshot['inputs']:
                inp=snapshot['inputs'][source['id']]
                if source.get('revision')!=inp.get('revision') or (inp.get('sha256') and source.get('artifact_hash')!='sha256:'+inp['sha256']):
                    errors.append(d['variant_id']+': source revision/hash disagrees with cache')
        for claim in d['evidence']['items'] or []:
            for reference in claim['references']:
                sid=reference['source_id'];location=reference['location']
                if sid in snapshot['inputs'] and not any(location.startswith(p+':') or location==p for s,p in file_keys if s==sid):
                    errors.append(d['variant_id']+': cache has no referenced file '+location)
    if errors:
        print('\n'.join(errors));return 1
    if args.self_test:
        self_test(schema,records,registry)
    print('check-game-mechanics: OK — '+str(len(records))+' records; schema, identity, references, evidence and cache verified')
    return 0

if __name__=='__main__':
    try:
        sys.exit(main())
    except (ValueError,KeyError,TypeError,OSError) as exc:
        print('check-game-mechanics: ERROR — '+str(exc),file=sys.stderr);sys.exit(1)
