#!/usr/bin/env python3
"""Atlas trial 1: stage1-core-sets-v1 feature tokens, distances and neighbours.

Python standard library only. Reads the canonical mechanics records and the
stage-1 check record; never writes to them. The specification is
docs/atlas-spec.md; the original contract is in docs/history/atlas-plan-and-trials.md ("実装用契約案"). The projection and Axes
values (layouts.json) are produced afterwards by build-atlas-layout.py; this script
removes a stale layouts.json (and clusters.json, build-atlas-clusters.py) so old coordinates
and groups never pair with new distances.
"""
import argparse
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MECHANICS = ROOT / 'games/mechanics'
OUT = ROOT / 'docs/data/atlas'

FORMAT_VERSION = 'atlas-0.1'
GENERATOR_VERSION = '0.9.2'
PROFILE = 'stage1-core-sets-v1'
FEATURE_VERSION = 'stage1-core-sets-v1/tokens-1.2'
CATEGORIES = ['Input', 'Actions', 'Interactions', 'Role transitions',
              'Resource conversion', 'Space/Time', 'Scoring', 'Progression', 'Purpose', 'Mechanic tags']
# Author's provisional weights (plan: 著者原案の重み). Not a settled value.
WEIGHTS = {'Input': 1, 'Actions': 1, 'Interactions': 1.5, 'Role transitions': 1.5,
           'Resource conversion': 1.5, 'Space/Time': 1, 'Scoring': 1, 'Progression': 1,
           # tokens-1.0 (author 2026-11-06, docs/history/atlas-token-audits.md): operation purpose and game mechanic tags from
           # the author's 2023 tag index, as their own categories; weights chosen in the audit's trial.
           'Purpose': 1.5, 'Mechanic tags': 0.5}
# Categories whose tokens may rest on inferred claims only (author 2026-11-06: tags the surveyor judged for games
# the author never tagged are used, at a lower weight). Elsewhere a token needs an explicit claim.
INFERRED_ALLOWED = {'Mechanic tags'}
# Categories compared only when both games have tokens: the tag index is not exhaustive, so a game without tags is
# not known to lack the mechanics (author 2026-11-06).
BOTH_REQUIRED = {'Mechanic tags'}
# tokens-1.1 (author 2026-11-06, docs/history/atlas-token-audits.md): a purpose that only restates the action category is
# already counted by Input's signal>action token, so signal>purpose is not emitted for these pairs. purpose=<value>
# stays (it is the one Purpose token shared with actions whose category differs).
CATEGORY_RESTATED_BY_PURPOSE = {'move': {'move'}, 'aim': {'adjust_angle'}, 'place': {'locate'}, 'rotate': {'rotate'},
                                'attack': {'shoot', 'attack'}, 'select': {'select'}, 'detach': {'detach'},
                                'defend': {'defend'}, 'evade': {'avoid'}, 'accelerate': {'thrust'}}
# The 15 required slots of the stage-1 check table and the pointer each must select.
SLOTS = {
    'gameplay_mappings': ('Input', '/input/data'),
    'functional_actions': ('Actions', '/actions/items'),
    'main_interactions': ('Interactions', '/interactions/data/items'),
    'ongoing_relationships': ('Interactions', '/interactions/data/object_relationships'),
    'same_instance_changes': ('Role transitions', '/role_transitions/items'),
    'main_state_categories': ('Resource conversion', '/state_variables/items'),
    'inputs_outputs_consumption': ('Resource conversion', '/conversions/items'),
    'space_and_persistence': ('Space/Time', '/space/data'),
    'time_and_timing': ('Space/Time', '/time/data'),
    'score_triggers': ('Scoring', '/scoring/data/events'),
    'score_modifiers': ('Scoring', '/scoring/data/modifiers'),
    'structure': ('Progression', '/progression/data/structure'),
    'advancement': ('Progression', '/progression/data/advancement_conditions'),
    'difficulty': ('Progression', '/progression/data/difficulty_changes'),
    'termination_and_penalties': ('Progression', '/termination/data'),
}
TOKEN_DEFINITIONS = {
    'Input': ['signal=<signal.category> for signals referenced by gameplay mappings',
              'temporal=<mapping.temporal_mode>',
              'signal>action=<signal.category>><action.category> per mapping',
              'key_range=<signal.key_range> for a mapped signal whose key choice is the operation (tokens-1.2)'],
    'Actions': ['action=<category>',
                'action=<category>|continuous=<bool>|automatic=<bool> when both are known'],
    'Interactions': ['interaction=<actor role>|<effect.operation>|<effect target role> for every single-role pair, '
                     'per effect; operation "-" and the interaction target when effects is empty',
                     'trigger_op=<trigger.category>|<effect.operation> per effect; tokens-0.8 (author 2026-11-05): '
                     'no trigger_op when trigger.category is null (continuous per-update processing has no trigger)',
                     'relation=<subject role>|<relation>|<object role> for every single-role pair',
                     'entity refs become each of their roles ({} if none), state refs state:<category>, '
                     'action refs action:<category>, other refs their kind, null none',
                     'tokens-0.2 (author 2026-10-22, option d): role sets split into single roles and the '
                     'actor|trigger|operation|target tuple split into two fragments',
                     'tokens-0.6 (author 2026-10-24): the target role is dropped from a split when the entity '
                     'has another role, so "a weapon destroys a target" does not repeat "a weapon destroys an enemy"'],
    'Role transitions': ['transition=-{remove_roles}+{add_roles}',
                         'tokens-0.7 (author 2026-11-05): rows recording the player\'s invulnerability after a miss or '
                         'on (re)appearing give no token; see RECOVERY_INVULNERABILITY (extended the same day to an '
                         'enemy\'s harmless grace on appearing: Labyracer, ENEMY_SPAWN_GRACE)'],
    'Resource conversion': ['state=<state.category>',
                            'conversion=<input>|consumed=<bool>><output> per input/output pair'],
    'Space/Time': ['dimensions, boundary, connectivity, scrolling, camera, persistence=<kind>|<scope>',
                   'time=<progression>, input_dependency, time_manipulation=<category>|<usage>, timing=<category>',
                   'tokens-0.3 (author 2026-10-23): usage=menu time manipulation (menu pause) gives no token; '
                   'it is a menu operation and acted as a platform proxy',
                   'rendering, free text, quantities excluded'],
    'Scoring': ['score_trigger=<trigger.category>', 'score_modifier=<category>',
                'score_survival_relation excluded'],
    'Progression': ['structure=<value>', 'advancement=<category>', 'difficulty=<direction>|<target>',
                    'termination=<scope>|<outcome>|<category>', 'penalty=continues:<continues_scope>'],
    'Purpose': ['purpose=<value> per action (and per pickup interaction) purpose, vocabulary 0.6',
                'signal>purpose=<signal.category>><value> per mapping and mapped action purpose, except a purpose that '
                'restates the action category (tokens-1.1, CATEGORY_RESTATED_BY_PURPOSE)',
                'item>purpose=<value> for a pickup interaction purpose (the author\'s on got item tags)',
                'tokens-1.0 (author 2026-11-06): the author\'s 2023 operation tag verbs, atlas-omission-audit.md'],
    'Mechanic tags': ['tag=<tag> per game.data.mechanic_tags item (author index or surveyor judgement)',
                      'tokens-1.0 (author 2026-11-06): inferred claims are accepted in this category only'],
}
LABELS = ('(unverified)', '(inferred)')
# Rows whose free text carries a label (plan: 根拠の種類と確定していない値, author 2026-10-22).
# Key: (variant_id, label pointer). Value: (decision, token unit pointer, reason).
# A labelled row in a token unit that is not listed here stops generation.
LABEL_DECISIONS = {
    ('swf-f514c28a-standard', '/interactions/data/items/4/effects/0/expression'): (
        'exclude', '/interactions/data/items/4/effects/0',
        'Author 2026-10-22: the receiver of the time-freeze effect is the decompiled _temp_, so the effect '
        'target itself is unresolved; the effect-derived token is removed.'),
    ('windows-1a4e316-psy', '/interactions/data/items/4/notes'): (
        'keep', '/interactions/data/items/4',
        'Author 2026-10-22: the label leaves the intent and in-play frequency unverified; the implemented branch '
        'and its classified actor/trigger/effects are explicit.'),
    ('swf-84025757-standard', '/space/data/boundary_scope'): (
        'keep', '/space/data',
        'Author 2026-10-22: the label concerns whether scrolled objects cycle in range; the bounded player area '
        'behind the boundary token is explicit.'),
}

# Effects recorded as implemented but not part of the design (author 2026-10-23): in the jsgame256 games the
# collision resets score and the frame counter T only because of the 256-character limit. The records keep them;
# Atlas drops the tokens these effects produce. Key: (variant_id, effect pointer).
JSGAME256_RESET = ('Author 2026-10-23: restarting is not a feature of the game but a forced consequence of '
                   'implementing it within 256 characters.')
CONSTRAINT_EXCLUSIONS = {
    ('inoutcar-web-f75cdd0-standard', '/interactions/data/items/0/effects/0'): JSGAME256_RESET,
    ('inoutcar-web-f75cdd0-standard', '/interactions/data/items/0/effects/1'): JSGAME256_RESET,
    ('lineart-web-f75cdd0-standard', '/interactions/data/items/0/effects/0'): JSGAME256_RESET,
    ('lineart-web-f75cdd0-standard', '/interactions/data/items/0/effects/1'): JSGAME256_RESET,
    ('snowdrop-web-f75cdd0-standard', '/interactions/data/items/1/effects/0'): JSGAME256_RESET,
    ('boxpress-web-f75cdd0-standard', '/interactions/data/items/0/effects/0'): JSGAME256_RESET,
    ('boxpress-web-f75cdd0-standard', '/interactions/data/items/0/effects/1'): JSGAME256_RESET,
    ('piyopoyon-web-f75cdd0-standard', '/interactions/data/items/1/effects/0'): JSGAME256_RESET,
    ('piyopoyon-web-f75cdd0-standard', '/interactions/data/items/1/effects/1'): JSGAME256_RESET,
}

# Rows recording the player's invulnerability after a miss or on (re)appearing (author 2026-11-05, tokens-0.7):
# a convention that makes a miss fair, not part of a game's design, and rare enough to pull games together.
# The records keep the rows; Atlas drops the role-transition tokens they produce. Titanion's rows were split
# first, so CLASSIC's capture-beam invulnerability (beam-target-off/on) stays. LaserShield's shield is a
# mechanic and is not listed. Key: (variant_id, row pointer).
RECOVERY_INVULNERABILITY = ('Author 2026-11-05: invulnerability after a miss or on (re)appearing is a convention '
                            'that keeps a miss fair, not a feature of the game.')
CONSTRAINT_EXCLUSIONS.update({
    ('windows-0-52-95975914-stage-set', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-52-95975914-stage-set', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-52-95975914-endless', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-52-95975914-endless', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-15-6ec5cf6f-normal', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-15-6ec5cf6f-normal', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-15-6ec5cf6f-twin-stick', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-15-6ec5cf6f-twin-stick', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-15-6ec5cf6f-double-play', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-15-6ec5cf6f-double-play', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-15-6ec5cf6f-mouse', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-15-6ec5cf6f-mouse', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-3-7d1d1cb9-classic', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-3-7d1d1cb9-classic', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-3-7d1d1cb9-basic', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-3-7d1d1cb9-basic', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-3-7d1d1cb9-modern', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('windows-0-3-7d1d1cb9-modern', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('windows-0-11-128c0485-standard', '/role_transitions/items/4'): RECOVERY_INVULNERABILITY,
    ('windows-0-11-128c0485-standard', '/role_transitions/items/5'): RECOVERY_INVULNERABILITY,
    ('web-25a5538b-standard', '/role_transitions/items/2'): RECOVERY_INVULNERABILITY,
    ('web-25a5538b-standard', '/role_transitions/items/3'): RECOVERY_INVULNERABILITY,
    ('web-7914fb48-standard', '/role_transitions/items/0'): RECOVERY_INVULNERABILITY,
    ('web-7914fb48-standard', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
    ('web-7914fb48-standard', '/role_transitions/items/2'): RECOVERY_INVULNERABILITY,
    ('flash-d9d0cea5-standard', '/role_transitions/items/1'): RECOVERY_INVULNERABILITY,
})

# An enemy that is harmless for a while after it appears (author 2026-11-05): the same fairness convention seen
# from the enemy's side. Labyracer's rows were split first, so its stun and freeze rows stay.
ENEMY_SPAWN_GRACE = ('Author 2026-11-05: an enemy being harmless for a while after it appears is the same '
                     'fairness convention as the player\'s invulnerability on appearing, not a feature of the game.')
CONSTRAINT_EXCLUSIONS.update({
    ('web-25a5538b-standard', '/role_transitions/items/4'): ENEMY_SPAWN_GRACE,
    ('web-25a5538b-standard', '/role_transitions/items/5'): ENEMY_SPAWN_GRACE,
})


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pointer(data, path):
    for part in path[1:].split('/') if path else []:
        part = part.replace('~1', '/').replace('~0', '~')
        data = data[int(part)] if isinstance(data, list) else data[part]
    return data


def strings(value, path):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from strings(child, path + '/' + key)
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from strings(child, path + '/' + str(i))
    elif isinstance(value, str):
        yield path, value


def roles(entity):
    return '{' + '+'.join(sorted(set(entity.get('roles') or []))) + '}'


class Extractor:
    """Turns one record and its check entry into category token sets with provenance."""

    def __init__(self, record, label_decisions, constraint_exclusions=None):
        self.r = record
        self.decisions = label_decisions
        self.constraints = CONSTRAINT_EXCLUSIONS if constraint_exclusions is None else constraint_exclusions
        self.constraint_excluded = []
        self.sequence_rows = 0
        self.vid = record['variant_id']
        self.claims = {c['id']: c['status'] for c in record['evidence']['items'] or []}
        self.targets = [(c['id'], t) for c in record['evidence']['items'] or [] for t in c['targets']]
        self.index = {}
        for kind, route in (('entity', '/entities/items'), ('state', '/state_variables/items'),
                            ('action', '/actions/items'), ('interaction', '/interactions/data/items')):
            for item in pointer(record, route) or []:
                self.index[kind + ':' + item['id']] = item
        self.tokens = {c: {} for c in CATEGORIES}
        self.evidence_excluded = []
        self.label_rows = []
        self.undecided = []
        self.unclassified = []
        self.problems = []
        self.gaps = []
        self.summaries = []

    # -- references and evidence -------------------------------------------------
    def describe(self, ref):
        if ref is None:
            return 'none'
        kind = ref.split(':', 1)[0]
        item = self.index.get(ref)
        if kind == 'entity' and item is not None:
            return roles(item)
        if kind == 'state' and item is not None:
            return 'state:' + str(item.get('category'))
        if kind == 'action' and item is not None:
            return 'action:' + str(item.get('category'))
        return kind

    def role_alternatives(self, ref):
        """An entity ref as its single roles ({} if it has none; target only when alone); other refs as describe()."""
        item = self.index.get(ref) if ref else None
        if ref and ref.startswith('entity:') and item is not None:
            split = set(item.get('roles') or [])
            # `target` is an extra role for whatever is acted on; beside a more specific role it only repeats
            # that role's token (author 2026-10-24, tokens-0.6). An entity that is only a target keeps it.
            if len(split) > 1:
                split.discard('target')
            return sorted(split) or ['{}']
        return [self.describe(ref)]

    def statuses(self, evidence_ids):
        return sorted({self.claims.get(e, 'missing') for e in evidence_ids or []})

    def row_evidence(self, row, evidence_ids):
        """The row's own evidence_ids; when empty, claims whose targets cover the row."""
        if evidence_ids:
            return list(evidence_ids), 'row'
        covering = [cid for cid, t in self.targets if row == t or row.startswith(t + '/')]
        return sorted(set(covering)), 'claim_targets'

    def via_player(self, ref, role):
        """True when `role` is another role of an entity that is also the player (role split, option d)."""
        item = self.index.get(ref) if ref else None
        return bool(ref and ref.startswith('entity:') and item is not None and role != 'player'
                    and 'player' in (item.get('roles') or []))

    def add(self, category, token, unit, row, evidence_ids, describes=None, player_entity=False):
        """Add a token produced by `unit` (a JSON Pointer) whose evidence row is `row`."""
        if 'None' in re.split(r'[=|>{}+:]', token):
            self.unclassified.append({'category': category, 'pointer': unit, 'token': token})
            return
        evidence_ids, basis = self.row_evidence(row, evidence_ids)
        status = self.statuses(evidence_ids)
        if 'missing' in status:
            self.problems.append(unit + ': evidence id without claim')
            return
        if 'explicit' not in status and category not in INFERRED_ALLOWED:
            self.evidence_excluded.append({'category': category, 'token': token, 'pointer': unit,
                                           'claim_ids': evidence_ids, 'claim_status': status,
                                           'evidence_basis': basis,
                                           'reason': 'only inferred/uncertain claims support this row'
                                           if evidence_ids else 'no claim supports this row'})
            return
        reason = self.constraints.get((self.vid, unit))
        if reason:
            excluded = {'category': category, 'token': token, 'pointer': unit, 'reason': reason}
            if excluded not in self.constraint_excluded:
                self.constraint_excluded.append(excluded)
            return
        decision = self.label_decision(unit, row)
        if decision == 'exclude':
            return self.excluded_by_label(category, token, unit)
        if decision == 'undecided':
            return
        entry = self.tokens[category].setdefault(token, [])
        source = {'pointer': unit, 'claim_ids': evidence_ids, 'claim_status': status}
        if basis != 'row':
            source['evidence_basis'] = basis
        if describes:
            source['describes'] = list(describes)
        if player_entity:
            source['player_entity'] = True  # the viewer notes "(the player)" (author 2026-10-23)
        if source not in entry:
            entry.append(source)

    def label_decision(self, unit, row):
        """Apply LABEL_DECISIONS to labels in the row's free text that bear on this token unit."""
        result = 'keep'
        for path, text in strings(pointer(self.r, row), row):
            if not any(label in text for label in LABELS):
                continue
            rest = path[len(row):]
            if rest.startswith('/effects/'):
                effect = row + '/'.join(rest.split('/')[:3])
                if effect != unit:
                    # The label qualifies an effect this token does not derive from.
                    self.note_label(path, unit, 'keep', 'Label is on an effect that does not produce this token.')
                    continue
            key = (self.vid, path)
            if key not in self.decisions:
                self.undecided.append({'pointer': path, 'unit': unit, 'text': text})
                result = 'undecided'
                continue
            decision, target, reason = self.decisions[key]
            if not (unit == target or unit.startswith(target + '/')):
                raise SystemExit('label decision %s targets %s, not %s' % (path, target, unit))
            self.note_label(path, unit, decision, reason)
            if decision == 'exclude':
                result = 'exclude'
        return result

    def note_label(self, path, unit, decision, reason):
        if not any(r['label_pointer'] == path and r['unit'] == unit for r in self.label_rows):
            self.label_rows.append({'label_pointer': path, 'unit': unit, 'decision': decision, 'reason': reason})

    def excluded_by_label(self, category, token, unit):
        for row in self.label_rows:
            if row['unit'] == unit and row['decision'] == 'exclude':
                row.setdefault('tokens', [])
                if {'category': category, 'token': token} not in row['tokens']:
                    row['tokens'].append({'category': category, 'token': token})

    def summarises(self, row, kind, unit):
        """A row that `describes` another row of the same kind adds no independent token."""
        same = [d for d in row.get('describes') or [] if d.startswith(kind + ':')]
        if same:
            self.summaries.append({'pointer': unit, 'describes': same})
        return bool(same)

    # -- categories ----------------------------------------------------------------
    def run(self):
        r = self.r
        data = r['input']['data']
        signals = {s['id']: s for s in data.get('signals') or []}
        sig_index = {s['id']: i for i, s in enumerate(data.get('signals') or [])}
        for i, m in enumerate(data.get('mappings') or []):
            unit = '/input/data/mappings/%d' % i
            ev = m.get('evidence_ids')
            acts = [self.index.get(a) for a in m.get('action_ids') or []]
            for sid in m.get('signal_ids') or []:
                sig = signals.get(sid.split(':', 1)[1])
                cat = sig.get('category') if sig else None
                self.add('Input', 'signal=%s' % cat, unit, unit, ev)
                if sig and sig.get('key_range'):
                    # tokens-1.2 (author 2026-11-06): the key chosen is itself the operation (whole keyboard).
                    sunit = '/input/data/signals/%d' % sig_index[sig['id']]
                    self.add('Input', 'key_range=%s' % sig['key_range'], sunit, sunit, sig.get('evidence_ids'))
                for a in acts:
                    self.add('Input', 'signal>action=%s>%s' % (cat, a and a.get('category')), unit, unit, ev)
                    for purpose in (a or {}).get('purpose') or []:
                        if purpose in CATEGORY_RESTATED_BY_PURPOSE.get(a.get('category'), ()):
                            continue
                        self.add('Purpose', 'signal>purpose=%s>%s' % (cat, purpose), unit, unit, ev)
            for mode in m.get('temporal_mode') or []:
                self.add('Input', 'temporal=%s' % mode, unit, unit, ev)

        for i, a in enumerate(r['actions']['items'] or []):
            unit = '/actions/items/%d' % i
            if not a.get('effects'):
                # Plan: a known effect left only in prose is a record gap, not a confirmed slot.
                self.gaps.append(unit + ': action without typed effects (record repair needed)')
            self.add('Actions', 'action=%s' % a.get('category'), unit, unit, a.get('evidence_ids'))
            if a.get('continuous') is not None and a.get('automatic') is not None:
                self.add('Actions', 'action=%s|continuous=%s|automatic=%s' % (
                    a['category'], str(a['continuous']).lower(), str(a['automatic']).lower()),
                    unit, unit, a.get('evidence_ids'))
            for purpose in a.get('purpose') or []:
                self.add('Purpose', 'purpose=%s' % purpose, unit, unit, a.get('evidence_ids'))
        for i, x in enumerate(r['interactions']['data']['items'] or []):
            for purpose in x.get('purpose') or []:
                row = '/interactions/data/items/%d' % i
                self.add('Purpose', 'item>purpose=%s' % purpose, row, row, x.get('evidence_ids'))
                self.add('Purpose', 'purpose=%s' % purpose, row, row, x.get('evidence_ids'))
        for i, t in enumerate(((r['game'] or {}).get('data') or {}).get('mechanic_tags') or []):
            unit = '/game/data/mechanic_tags/%d' % i
            self.add('Mechanic tags', 'tag=%s' % t['tag'], unit, unit, t.get('evidence_ids'))

        for i, x in enumerate(r['interactions']['data']['items'] or []):
            row = '/interactions/data/items/%d' % i
            if self.summarises(x, 'interaction', row):
                continue
            trigger = (x.get('trigger') or {}).get('category')
            effects = [(row + '/effects/%d' % j, e.get('operation'), e.get('target'))
                       for j, e in enumerate(x.get('effects') or [])] or [(row, '-', x.get('target'))]
            for unit, operation, target in effects:
                # Two skeleton fragments per effect (author 2026-10-22, option d): who does what to whom,
                # and which trigger leads to which operation. Role sets are split into single roles.
                for actor in self.role_alternatives(x.get('actor')):
                    for receiver in self.role_alternatives(target):
                        self.add('Interactions', 'interaction=%s|%s|%s' % (actor, operation, receiver),
                                 unit, row, x.get('evidence_ids'), x.get('describes'),
                                 self.via_player(x.get('actor'), actor) or self.via_player(target, receiver))
                if trigger is not None:  # null: continuous per-update processing, no trigger (tokens-0.8)
                    self.add('Interactions', 'trigger_op=%s|%s' % (trigger, operation),
                             unit, row, x.get('evidence_ids'), x.get('describes'))
        for i, o in enumerate(r['interactions']['data']['object_relationships'] or []):
            unit = '/interactions/data/object_relationships/%d' % i
            for subject in self.role_alternatives(o.get('subject')):
                for obj in self.role_alternatives(o.get('object')):
                    self.add('Interactions', 'relation=%s|%s|%s' % (subject, o.get('relation'), obj),
                             unit, unit, o.get('evidence_ids'), None,
                             self.via_player(o.get('subject'), subject) or self.via_player(o.get('object'), obj))

        for i, t in enumerate(r['role_transitions']['items'] or []):
            unit = '/role_transitions/items/%d' % i
            self.add('Role transitions', 'transition=-{%s}+{%s}' % (
                '+'.join(sorted(set(t.get('remove_roles') or []))), '+'.join(sorted(set(t.get('add_roles') or [])))),
                unit, unit, t.get('evidence_ids'))

        for i, s in enumerate(r['state_variables']['items'] or []):
            unit = '/state_variables/items/%d' % i
            self.add('Resource conversion', 'state=%s' % s.get('category'), unit, unit, s.get('evidence_ids'))
        for i, c in enumerate(r['conversions']['items'] or []):
            unit = '/conversions/items/%d' % i
            if self.summarises(c, 'conversion', unit):
                continue
            for inp in c.get('inputs') or []:
                for out in c.get('outputs') or []:
                    consumed = inp.get('consumed')
                    self.add('Resource conversion', 'conversion=%s|consumed=%s>%s' % (
                        self.describe(inp.get('ref')), 'unknown' if consumed is None else str(consumed).lower(),
                        self.describe(out.get('ref'))), unit, unit, c.get('evidence_ids'), c.get('describes'))

        space, sev = r['space']['data'], r['space'].get('evidence_ids')
        for key, name in (('gameplay_dimensions', 'dimensions'), ('scrolling', 'scrolling'), ('camera', 'camera')):
            self.add('Space/Time', '%s=%s' % (name, space.get(key)), '/space/data/' + key, '/space/data', sev)
        for key, name in (('boundaries', 'boundary'), ('connectivity', 'connectivity')):
            for v in space.get(key) or []:
                self.add('Space/Time', '%s=%s' % (name, v), '/space/data/' + key, '/space/data', sev)
        for i, p in enumerate(space.get('persistence') or []):
            unit = '/space/data/persistence/%d' % i
            self.add('Space/Time', 'persistence=%s|%s' % (p.get('kind'), p.get('scope')), unit, unit,
                     p.get('evidence_ids'))
        time, tev = r['time']['data'], r['time'].get('evidence_ids')
        self.add('Space/Time', 'time=%s' % time.get('progression'), '/time/data/progression', '/time/data', tev)
        self.add('Space/Time', 'input_dependency=%s' % time.get('input_dependency'),
                 '/time/data/input_dependency', '/time/data', tev)
        for i, m in enumerate(time.get('manipulation') or []):
            unit = '/time/data/manipulation/%d' % i
            if m.get('usage') == 'menu':
                continue  # menu operations are outside the comparison (author 2026-10-23, tokens-0.3)
            self.add('Space/Time', 'time_manipulation=%s|%s' % (m.get('category'), m.get('usage')), unit, unit,
                     m.get('evidence_ids'))
        for i, d in enumerate(time.get('timing_dependencies') or []):
            unit = '/time/data/timing_dependencies/%d' % i
            if d.get('category') == 'sequence':
                # Recorded as the order of processing within a frame (252 of 255 rows, token audit), not a rule
                # the player meets; kept in the records, left out of the comparison (author 2026-10-23, tokens-0.5).
                self.sequence_rows += 1
                continue
            self.add('Space/Time', 'timing=%s' % d.get('category'), unit, unit, d.get('evidence_ids'))

        for i, e in enumerate(r['scoring']['data'].get('events') or []):
            unit = '/scoring/data/events/%d' % i
            if self.summarises(e, 'event', unit):
                continue
            self.add('Scoring', 'score_trigger=%s' % (e.get('trigger') or {}).get('category'), unit, unit,
                     e.get('evidence_ids'), e.get('describes'))
        for i, m in enumerate(r['scoring']['data'].get('modifiers') or []):
            unit = '/scoring/data/modifiers/%d' % i
            self.add('Scoring', 'score_modifier=%s' % m.get('category'), unit, unit, m.get('evidence_ids'))

        prog, pev = r['progression']['data'], r['progression'].get('evidence_ids')
        for v in prog.get('structure') or []:
            self.add('Progression', 'structure=%s' % v, '/progression/data/structure', '/progression/data', pev)
        for i, a in enumerate(prog.get('advancement_conditions') or []):
            unit = '/progression/data/advancement_conditions/%d' % i
            self.add('Progression', 'advancement=%s' % a.get('category'), unit, unit, a.get('evidence_ids'))
        for i, d in enumerate(prog.get('difficulty_changes') or []):
            unit = '/progression/data/difficulty_changes/%d' % i
            self.add('Progression', 'difficulty=%s|%s' % (d.get('direction'), self.describe(d.get('target'))),
                     unit, unit, d.get('evidence_ids'))
        term = r['termination']['data']
        for i, t in enumerate(term.get('conditions') or []):
            unit = '/termination/data/conditions/%d' % i
            self.add('Progression', 'termination=%s|%s|%s' % (t.get('scope'), t.get('outcome'), t.get('category')),
                     unit, unit, t.get('evidence_ids'))
        for i, p in enumerate(term.get('penalties_without_termination') or []):
            unit = '/termination/data/penalties_without_termination/%d' % i
            self.add('Progression', 'penalty=continues:%s' % p.get('continues_scope'), unit, unit,
                     p.get('evidence_ids'))
        return self


def slot_states(record, check):
    """Validate the check entry against the record; return per-category state and problems."""
    problems, slot_rows = [], []
    by_name = {}
    for group in check['groups']:
        for slot in group['slots']:
            by_name[slot['name']] = (group['category'], slot)
    if set(by_name) != set(SLOTS):
        problems.append('check slots differ from the profile: %s' % sorted(set(by_name) ^ set(SLOTS)))
    category_slots = {c: [] for c in CATEGORIES}
    for name, (category, path) in SLOTS.items():
        if name not in by_name:
            category_slots[category].append('missing')
            continue
        group, slot = by_name[name]
        if group != category or slot['selection'] != [path]:
            problems.append('%s: selection/category differs from the profile' % name)
        try:
            target = pointer(record, path)
        except (KeyError, IndexError, ValueError):
            target = None
            problems.append('%s: selection does not resolve' % name)
        status = slot['status']
        if isinstance(target, list) and target and isinstance(target[0], dict):
            ids = [x['id'] for x in target]
            if slot['record_ids'] and set(slot['record_ids']) != set(ids):
                problems.append('%s: check record_ids %s do not match record items %s' % (
                    name, sorted(set(slot['record_ids']) - set(ids)), sorted(set(ids) - set(slot['record_ids']))))
        if status == 'known_absent' and target not in ([], None):
            problems.append('%s: known_absent but the selection is not empty' % name)
        if status == 'confirmed' and target == []:
            status = 'known_absent'  # confirmed empty array: a known empty set
        if target is None and status != 'known_absent':
            status = 'incomplete'
        if status not in ('confirmed', 'known_absent'):
            status = 'incomplete'
        category_slots[category].append(status)
        slot_rows.append({'name': name, 'category': category, 'status': slot['status'], 'effective': status,
                          'selection': slot['selection'], 'record_ids': slot['record_ids'],
                          'claim_ids': slot['claim_ids'], 'scope': slot['scope']})
    return category_slots, slot_rows, problems


def category_state(slot_statuses, tokens, dropped):
    if any(s != 'confirmed' and s != 'known_absent' for s in slot_statuses):
        return 'incomplete'
    if tokens:
        return 'known_present'
    if all(s == 'known_absent' for s in slot_statuses):
        return 'known_absent'
    # Confirmed slots that yield no usable token: absence is not established.
    return 'incomplete' if dropped else 'known_absent'


# Tokens held by 40% or more of the variants (author 2026-11-05, tokens-0.9). A common token is not evidence of
# similarity. Where the minority side is meaningful it becomes the token instead ("has no ..."); where the other values
# are already their own tokens (3D, turn-based, wrap, stages, ...) only the majority value is dropped; otherwise the
# token is dropped. Near-even splits (press, hold, instant input, collision ends the run, automatic movement,
# multiplier, a loss continues the run) stay as they are. The records are unchanged.
COMMON_DROP = {
    ('Space/Time', 'time=realtime'), ('Space/Time', 'input_dependency=independent'), ('Space/Time', 'dimensions=2d'),
    ('Space/Time', 'boundary=bounded'), ('Space/Time', 'connectivity=continuous'), ('Space/Time', 'camera=fixed'),
    ('Space/Time', 'scrolling=none'), ('Progression', 'structure=endless'),
    ('Resource conversion', 'state=position'), ('Resource conversion', 'state=difficulty'),
    ('Resource conversion', 'state=speed'), ('Resource conversion', 'state=time'), ('Resource conversion', 'state=mode'),
    ('Resource conversion', 'state=multiplier'), ('Resource conversion', 'state=configuration'),
    ('Resource conversion', 'state=orientation'),
    ('Interactions', 'trigger_op=collision|modify_state'), ('Interactions', 'trigger_op=collision|destroy'),
    ('Interactions', 'trigger_op=state_threshold|modify_state'), ('Interactions', 'trigger_op=collision|score'),
    ('Interactions', 'trigger_op=state_threshold|destroy'), ('Progression', 'difficulty=increase|state:difficulty'),
}
# Common token -> (absence token, the record part whose contents establish the absence).
COMMON_INVERT = {
    ('Resource conversion', 'state=score'): ('absent:state=score', '/state_variables/items'),
    ('Actions', 'action=move'): ('absent:action=move', '/actions/items'),
    ('Input', 'temporal=continuous'): ('absent:temporal=continuous', '/input/data'),
}


def apply_common_token_rules(ex):
    tokens = ex.tokens
    for category, token in COMMON_DROP:
        tokens[category].pop(token, None)
    for (category, token), (absent, pointer) in COMMON_INVERT.items():
        if tokens[category].pop(token, None) is not None or not tokens[category]:
            continue
        # The absence rests on the claims that cover the whole record part (its section evidence).
        section = ex.r[pointer.split('/')[1]]
        claims = [c for c in section.get('evidence_ids') or [] if 'explicit' in ex.statuses([c])]
        if claims:
            tokens[category][absent] = [{'pointer': pointer, 'claim_ids': claims, 'claim_status': ex.statuses(claims),
                                         'evidence_basis': 'absence'}]


def extract(record, check, label_decisions=LABEL_DECISIONS, constraint_exclusions=None):
    ex = Extractor(record, label_decisions, constraint_exclusions).run()
    apply_common_token_rules(ex)
    category_slots, slot_rows, problems = slot_states(record, check)
    problems += ex.problems
    dropped = {c: any(x['category'] == c for x in ex.evidence_excluded + ex.unclassified) for c in CATEGORIES}
    for row in ex.label_rows:
        for t in row.get('tokens', []):
            dropped[t['category']] = True
    states = {c: category_state(category_slots[c], ex.tokens[c], dropped[c]) for c in CATEGORIES}
    if ex.gaps:
        states['Actions'] = 'incomplete'
    return {'tokens': ex.tokens, 'states': states, 'slots': slot_rows, 'problems': problems, 'gaps': ex.gaps,
            'evidence_excluded': ex.evidence_excluded, 'label_rows': ex.label_rows,
            'constraint_excluded': ex.constraint_excluded, 'sequence_rows': ex.sequence_rows,
            'undecided': ex.undecided, 'unclassified': ex.unclassified}


# Initial Axes (plan: 初期Axesの定義); values are computed by build-atlas-layout.py into layouts.json.
AXES = {
    'signal_variety': {
        'label': 'Signal variety',
        'definition': 'Distinct signal.category values referenced by in-scope gameplay mappings '
                      '(stage-1 main rules). Non-negative integer; 0 when no gameplay mapping is confirmed.',
        'source': 'Input tokens signal=<category> (explicit rows only; synonyms and devices merged)',
    },
    'automation': {
        'label': 'Automation',
        'definition': 'In-scope functional actions with automatic=true divided by all in-scope functional '
                      'actions (stage-1 main rules). 0-1; null if any action has automatic unknown, any action '
                      'row lacks explicit support, or there is no action.',
        'source': '/actions/items selected by the functional_actions slot',
    },
    # Author 2026-10-23 (axis review): only transitions that both drop and gain roles count, so recording an
    # object's appearance/exit phases in detail no longer inflates the value (was role_transformation_types).
    'role_swaps': {
        'label': 'Role swaps',
        'definition': 'Distinct same-instance role transitions that both remove and add roles, e.g. hazard -> '
                      'collectible (stage-1 main rules). Transitions that only add or only remove roles (appearing, '
                      'leaving) are not counted. Non-negative integer; 0 when absence is confirmed.',
        'source': 'Role transitions tokens transition=-{a...}+{b...} with both sides non-empty',
    },
    'year': {
        'label': 'Year',
        'definition': 'First year of the catalog entry (or the earliest of several). Estimates are included and '
                      'marked; works outside the catalog have no year. Not the year of the surveyed version.',
        'source': 'docs/data/works.json chronology.date_start via variants.json catalog',
    },
}
DEFAULT_AXES = ['signal_variety', 'automation']
# A nearest game this far or further is not shown as similar; with none closer the viewer says "No close games"
# (author 2026-11-05). The three nearest are still kept with close=false for comparison and checks.
# Re-chosen 2026-11-06 (author) after tokens-0.9: about as many variants have no close game as with 0.6 before.
CLOSE_LIMIT = 0.7


def axes_for(variant, feature, record):
    """Axis values with scope, references and null reasons for one variant."""
    scope = 'stage-1 main rules (stage1-core-sets-v1)'
    out = {}
    states = variant['category_states']
    cats = feature['categories']

    signals = {t: s for t, s in cats['Input'].items() if t.startswith('signal=')}
    if states['Input'] == 'incomplete':
        out['signal_variety'] = {'value': None, 'null_reason': 'input slot incomplete', 'scope': scope}
    else:
        out['signal_variety'] = {'value': len(signals), 'scope': scope,
                                 'refs': sorted({src['pointer'] for s in signals.values() for src in s})}

    actions = record['actions']['items'] or []
    explicit = {src['pointer'] for t in cats['Actions'].values() for src in t}
    pointers = ['/actions/items/%d' % i for i in range(len(actions))]
    if states['Actions'] == 'incomplete' or not actions:
        out['automation'] = {'value': None, 'null_reason': 'no confirmed functional action', 'scope': scope}
    elif any(a.get('automatic') is None for a in actions):
        out['automation'] = {'value': None, 'null_reason': 'automatic unknown for an action', 'scope': scope}
    elif any(p not in explicit for p in pointers):
        out['automation'] = {'value': None, 'null_reason': 'an action row lacks explicit support', 'scope': scope}
    else:
        auto = sum(1 for a in actions if a['automatic'])
        out['automation'] = {'value': round(auto / len(actions), 6), 'automatic': auto, 'actions': len(actions),
                             'scope': scope, 'refs': pointers}

    swaps = {t: s for t, s in cats['Role transitions'].items() if re.match(r'transition=-\{.+\}\+\{.+\}$', t)}
    if states['Role transitions'] == 'incomplete':
        out['role_swaps'] = {'value': None, 'null_reason': 'role transition slot incomplete', 'scope': scope}
    else:
        out['role_swaps'] = {
            'value': len(swaps), 'scope': scope,
            'basis': 'confirmed absence' if states['Role transitions'] == 'known_absent' else 'enumerated transitions',
            'refs': sorted({src['pointer'] for s in swaps.values() for src in s})}

    dated = [(int(c['chronology']['date_start'][:4]), c) for c in variant.get('catalog') or []
             if (c.get('chronology') or {}).get('date_start')]
    if not variant.get('catalog'):
        out['year'] = {'value': None, 'null_reason': 'not in the catalog', 'scope': 'catalog chronology'}
    elif not dated:
        out['year'] = {'value': None, 'null_reason': 'catalog year unknown', 'scope': 'catalog chronology'}
    else:
        year, entry = min(dated, key=lambda x: x[0])
        chrono = entry['chronology']
        out['year'] = {'value': year, 'scope': 'catalog chronology', 'work_id': entry['work_id'],
                       'estimated': chrono.get('certainty') == 'inferred' or chrono.get('placement_basis') != 'release'}
    return out


def distance(a, b, weights=WEIGHTS):
    """a, b: category -> set of tokens. Returns the pair record of the contract."""
    per, active_weight, total = {}, 0.0, 0.0
    for c in CATEGORIES:
        A, B = set(a.get(c, ())), set(b.get(c, ()))
        union = A | B
        if c in BOTH_REQUIRED and not (A and B):
            union = set()
        if not union:
            per[c] = None
            continue
        d = 1 - len(A & B) / len(union)
        per[c] = d
        active_weight += weights[c]
        total += weights[c] * d
    if not active_weight:
        return {'distance': None, 'null_reason': 'no_active_category', 'categories': per,
                'active_categories': [], 'active_weight': 0}
    return {'distance': total / active_weight, 'categories': per,
            'active_categories': [c for c in CATEGORIES if per[c] is not None], 'active_weight': active_weight}


def contributions(pair, weights=WEIGHTS):
    return {c: (weights[c] * d / pair['active_weight'] if d is not None else None)
            for c, d in pair['categories'].items()}


def rank_neighbours(order, games, matrix, i, k=3):
    """Other-game neighbours (best variant per game, max k) and same-game variants."""
    best = {}
    for j, other in enumerate(order):
        if j == i or matrix[i][j] is None:
            continue
        key = (matrix[i][j], games[j], other)
        if games[j] == games[i]:
            continue
        if games[j] not in best or key < best[games[j]]:
            best[games[j]] = key
    ranked = sorted(best.values())
    same = sorted((matrix[i][j], other) for j, other in enumerate(order)
                  if j != i and games[j] == games[i] and matrix[i][j] is not None)
    return ranked[:k], same, ranked


def explain(fa, fb, pair, weights=WEIGHTS, limit=3):
    """Similarity reasons from shared tokens; differences from one-sided tokens."""
    shared = []
    for idx, c in enumerate(CATEGORIES):
        A, B = set(fa.get(c, {})), set(fb.get(c, {}))
        inter = sorted(A & B)
        if inter:
            score = weights[c] * len(inter) / len(A | B)
            shared.append((-score, idx, c, inter))
    shared.sort()
    reasons = [{'category': c, 'weighted_shared': round(-s, 6), 'shared': inter}
               for s, _, c, inter in shared[:limit]]
    diffs = []
    contrib = contributions(pair, weights)
    for idx, c in enumerate(CATEGORIES):
        A, B = set(fa.get(c, {})), set(fb.get(c, {}))
        # A category not compared for this pair (BOTH_REQUIRED with one side empty) is no difference.
        if A ^ B and contrib[c] is not None:
            diffs.append((-contrib[c], idx, c, sorted(A - B), sorted(B - A)))
    diffs.sort()
    differences = [{'category': c, 'contribution': round(-s, 6), 'only_a': oa, 'only_b': ob}
                   for s, _, c, oa, ob in diffs[:limit]]
    return reasons, differences


# Input colour families (plan: 色と説明の生成規則).
SIGNAL_FAMILIES = {'press': 'Discrete', 'release': 'Discrete', 'hold': 'Discrete', 'discrete_direction': 'Discrete',
                   'absolute_position': 'Continuous', 'relative_motion': 'Continuous', 'analog_value': 'Continuous',
                   'path': 'Gesture', 'gesture': 'Gesture', 'tap_frequency': 'Gesture'}


def input_family(states, tokens):
    """Discrete / Continuous / Gesture, Mixed for several, Automatic only, or Unknown."""
    if states['Input'] == 'incomplete':
        return 'Unknown'
    signals = [t.split('=', 1)[1] for t in tokens['Input'] if t.startswith('signal=')]
    if not signals:
        return 'Automatic only'
    families = {SIGNAL_FAMILIES.get(s) for s in signals}
    if None in families:
        return 'Unknown'
    return families.pop() if len(families) == 1 else 'Mixed'


def catalog_coverage(works, variants, targets):
    """Per catalog entry: compared variants, or why it is not compared (stage-1 target ledger)."""
    by_work = {}
    for t in targets:
        for wid in t['catalog_work_ids']:
            by_work.setdefault(wid, []).append(t)
    out = {}
    for wid, w in works.items():
        vids = [v['variant_id'] for v in variants if wid in v['catalog_work_ids']]
        if vids:
            out[wid] = {'status': 'compared', 'variant_ids': vids}
            continue
        rows = by_work.get(wid, [])
        if rows and all(r['stage1_status'] == 'out_of_scope' for r in rows):
            out[wid] = {'status': 'out_of_scope', 'kind': sorted({r['kind'] for r in rows})}
        else:
            out[wid] = {'status': 'not_compared', 'kind': sorted({r['kind'] for r in rows}),
                        'stage1_status': sorted({r['stage1_status'] for r in rows})}
    return out


def load_reference_checker():
    spec = importlib.util.spec_from_file_location('check_mechanics', ROOT / 'scripts/check-game-mechanics.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dump(path, value, indent=None):
    text = json.dumps(value, ensure_ascii=False, indent=indent, separators=None if indent else (',', ':'))
    path.write_text(text + '\n')


def build(out=OUT, checks_path=MECHANICS / 'stage1-checks.json', allow_synthetic=False):
    checker = load_reference_checker()
    schema = checker.load(MECHANICS / 'schema.json')
    registry = checker.load(MECHANICS / 'registry.json')
    checks = checker.load(checks_path)
    if checks['profile'] != PROFILE:
        raise SystemExit('check record profile %s is not %s' % (checks['profile'], PROFILE))
    works = {w['id']: w for w in json.loads((ROOT / 'docs/data/works.json').read_text())['works']}
    registry_games = {w['game_id']: w for w in registry['works']}

    hash_errors = []
    inputs = {}
    entries = []
    for check in checks['variants']:
        path = ROOT / check['record_path']
        digest = sha256(path)
        inputs[check['record_path']] = digest
        if digest != check['record_sha256']:
            hash_errors.append(check['record_path'])
        entries.append((check, path))
    if hash_errors:
        raise SystemExit('record_sha256 mismatch; stopping:\n' + '\n'.join(hash_errors))
    for rel in ('games/mechanics/stage1-checks.json', 'games/mechanics/vocabulary.json',
                'games/mechanics/registry.json', 'games/mechanics/schema.json', 'docs/data/works.json',
                'games/mechanics/stage1-targets.json'):
        inputs[rel] = sha256(ROOT / rel)

    variants, features, excluded_tokens, label_rows, undecided, constraint_rows = [], {}, [], [], [], []
    for check, path in entries:
        record = checker.load(path)
        vid, gid = record['variant_id'], record['game_id']
        reasons = []
        if record['record_kind'] != 'researched' and not allow_synthetic:
            reasons.append({'code': 'not_researched', 'detail': record['record_kind']})
        ref_errors = checker.validate(record, schema, registry)
        if ref_errors:
            reasons.append({'code': 'reference_check_failed', 'detail': ref_errors[:5]})
        if (gid, vid) != (check['game_id'], check['variant_id']):
            reasons.append({'code': 'check_identity_mismatch', 'detail': check['record_path']})
        if check['profile_status'] != 'eligible' or check['stage1_status'] != 'required_items_confirmed':
            reasons.append({'code': 'check_not_eligible', 'detail': [check['stage1_status'], check['profile_status']]})
        if record['survey_scope'].get('target') is None:
            reasons.append({'code': 'target_version_unknown', 'detail': 'survey_scope.target is null'})
        result = extract(record, check)
        if result['problems']:
            reasons.append({'code': 'check_selection_mismatch', 'detail': result['problems']})
        if result['gaps']:
            reasons.append({'code': 'record_gap', 'detail': result['gaps']})
        if result['undecided']:
            undecided += [dict(u, variant_id=vid) for u in result['undecided']]
        incomplete = [c for c, s in result['states'].items() if s == 'incomplete']
        if incomplete:
            reasons.append({'code': 'category_incomplete', 'detail': incomplete})
        if not result['tokens']['Actions']:
            reasons.append({'code': 'no_confirmed_action', 'detail': None})
        for x in result['evidence_excluded']:
            excluded_tokens.append(dict(x, variant_id=vid))
        for x in result['label_rows']:
            label_rows.append(dict(x, variant_id=vid))
        for x in result['constraint_excluded']:
            constraint_rows.append(dict(x, variant_id=vid))
        for x in result['unclassified']:
            excluded_tokens.append(dict(x, variant_id=vid, reason='unclassified value'))
        target = record['survey_scope'].get('target') or {}
        source_types = sorted({s['type'] for s in record['sources']})
        catalog = []
        for wid in record['catalog_work_ids']:
            w = works.get(wid)
            catalog.append({'work_id': wid, 'title': w and w['title'], 'platform_name': w and w['platform_name'],
                            'chronology': w and w['chronology']})
        variants.append({
            'game_id': gid, 'variant_id': vid, 'title': registry_games.get(gid, {}).get('title'),
            'catalog_work_ids': record['catalog_work_ids'],
            'target': {k: target.get(k) for k in ('platform', 'version', 'mode', 'revision', 'artifact_hash')},
            'record_path': check['record_path'], 'vocabulary_version': record['vocabulary_version'],
            'stage1_status': check['stage1_status'], 'profile_status_check': check['profile_status'],
            'category_states': result['states'], 'mapped': False, 'comparable': not reasons,
            'axes_available': False, 'excluded_reasons': reasons,
            'evidence_source_types': source_types, 'timing_sequence_rows': result['sequence_rows'],
            'author_statement_only': source_types == ['author_commentary'],
            'platforms': record['game']['data'].get('platforms'), 'catalog': catalog,
            # Where the survey read the work; the viewer links it for works outside the catalog (no image/link).
            'source_urls': list(dict.fromkeys(src['url'] for src in record['sources'] if src.get('url'))),
            'token_count': sum(len(t) for t in result['tokens'].values()),
            'input_family': input_family(result['states'], result['tokens']),
            # Tokens that exist here only as another role of the player's own entity (e.g. "a hazard destroys a target").
            'player_entity_tokens': sorted(t for c in CATEGORIES for t, srcs in result['tokens'][c].items()
                                           if all(src.get('player_entity') for src in srcs)),
            'row_count': len({src['pointer'].split('/effects/')[0] for t in result['tokens'].values()
                              for srcs in t.values() for src in srcs}),
        })
        features[vid] = {'game_id': gid, 'categories': result['tokens'], 'slots': result['slots']}
    if undecided:
        print('Label decisions needed (not decided automatically):', file=sys.stderr)
        for u in undecided:
            print('  %(variant_id)s %(pointer)s: %(text)s' % u, file=sys.stderr)
        raise SystemExit(2)

    order = [v['variant_id'] for v in variants if v['comparable']]
    games = [features[v]['game_id'] for v in order]
    sets = [{c: set(features[v]['categories'][c]) for c in CATEGORIES} for v in order]
    n = len(order)
    matrix = [[0.0] * n for _ in range(n)]
    per_category = {c: [] for c in CATEGORIES}
    pairs = {}
    for i in range(n):
        for j in range(i + 1, n):
            p = distance(sets[i], sets[j])
            pairs[(i, j)] = p
            matrix[i][j] = matrix[j][i] = p['distance']
            for c in CATEGORIES:
                d = p['categories'][c]
                per_category[c].append(None if d is None else round(d, 6))
    rounded = [[None if x is None else round(x, 6) for x in row] for row in matrix]

    neighbours = {}
    for i, vid in enumerate(order):
        top, same, ranked = rank_neighbours(order, games, matrix, i)
        def entry(d, other):
            j = order.index(other)
            p = pairs[(min(i, j), max(i, j))] if i != j else None
            reasons, diffs = explain(features[vid]['categories'], features[other]['categories'], p)
            return {'variant_id': other, 'game_id': features[other]['game_id'], 'distance': round(d, 6),
                    'profile': PROFILE, 'categories': {c: (None if x is None else round(x, 6))
                                                       for c, x in p['categories'].items()},
                    'contributions': {c: (None if x is None else round(x, 6)) for c, x in contributions(p).items()},
                    'active_weight': p['active_weight'], 'known_weight_fraction': 1,
                    'close': d < CLOSE_LIMIT, 'reasons': reasons, 'differences': diffs}
        cutoff_tie = len(ranked) > 3 and ranked[3][0] == ranked[2][0]
        neighbours[vid] = {'game_id': games[i], 'nearest': [entry(d, o) for d, _, o in top],
                           'same_game': [entry(d, o) for d, o in same], 'tie_beyond_cutoff': cutoff_tie,
                           'shortfall_reason': None if len(top) == 3 else 'fewer than 3 comparable games'}

    out.mkdir(parents=True, exist_ok=True)
    for name in ('layouts.json', 'clusters.json'):
        stale = out / name
        if stale.exists():
            # Features changed: old coordinates and groups must not be mixed with new distances (plan: 配置の更新).
            stale.unlink()
            print('removed stale %s; run build-atlas-layout.py and build-atlas-clusters.py' % name, file=sys.stderr)
    feature_doc = {'format_version': FORMAT_VERSION, 'feature_version': FEATURE_VERSION, 'variants': features}
    targets = json.loads((MECHANICS / 'stage1-targets.json').read_text())['candidates']
    variant_doc = {'format_version': FORMAT_VERSION, 'variants': variants,
                   'catalog_coverage': catalog_coverage(works, variants, targets)}
    distance_doc = {'format_version': FORMAT_VERSION, 'order': order, 'matrix': rounded,
                    'null_reasons': {}, 'categories_upper_triangle': per_category,
                    'upper_triangle_order': 'row-major i<j over order', 'weights': WEIGHTS}
    neighbour_doc = {'format_version': FORMAT_VERSION, 'profile': PROFILE, 'k': 3, 'close_limit': CLOSE_LIMIT,
                     'variants': neighbours}
    dump(out / 'features.json', feature_doc)
    dump(out / 'variants.json', variant_doc, indent=1)
    dump(out / 'distances.json', distance_doc)
    dump(out / 'neighbors.json', neighbour_doc)
    counts = {'variants': len(variants), 'comparable': len(order),
              'games': len({v['game_id'] for v in variants}),
              'comparable_games': len(set(games)),
              'excluded': {}}
    for v in variants:
        for r in v['excluded_reasons']:
            counts['excluded'][r['code']] = counts['excluded'].get(r['code'], 0) + 1
    manifest = {
        'format_version': FORMAT_VERSION, 'generator': 'scripts/build-atlas.py',
        'generator_version': GENERATOR_VERSION, 'profile': PROFILE, 'feature_version': FEATURE_VERSION,
        'schema_version': '0.1', 'vocabulary_versions': sorted({v['vocabulary_version'] for v in variants}),
        'vocabulary_policy': 'Tokens use each record\'s declared vocabulary values unchanged; '
                             'no cross-version mapping applied (trial 1).',
        'projection_version': None, 'projection': None, 'previous_version': None, 'alignment': None,
        'weights': WEIGHTS, 'categories': CATEGORIES, 'slots': {k: {'category': c, 'selection': p}
                                                                for k, (c, p) in SLOTS.items()},
        'token_definitions': TOKEN_DEFINITIONS,
        'distance': 'weighted mean over active categories of set Jaccard distance; null if no active category',
        'neighbors': 'D ascending, ties by game_id then variant_id; best variant per other game; max 3',
        'inputs_sha256': inputs, 'order': order, 'counts': counts,
        'excluded_variants': [{'variant_id': v['variant_id'], 'reasons': v['excluded_reasons']}
                              for v in variants if not v['comparable']],
        'evidence_rule': 'A token is kept only if its row cites at least one explicit claim.',
        'tokens_excluded': excluded_tokens, 'label_rows': label_rows,
        'constraint_exclusions': constraint_rows,
        'timing_sequence_rows_excluded': sum(v['timing_sequence_rows'] for v in variants),
        'outputs_sha256': {name: sha256(out / name) for name in
                           ('variants.json', 'features.json', 'distances.json', 'neighbors.json')},
    }
    dump(out / 'manifest.json', manifest, indent=1)
    print('atlas trial 1: %d variants, %d comparable (%d games); excluded %s' % (
        len(variants), len(order), len(set(games)), counts['excluded']))
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=OUT)
    args = parser.parse_args()
    build(args.out.resolve())
