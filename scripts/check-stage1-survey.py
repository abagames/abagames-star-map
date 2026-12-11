#!/usr/bin/env python3
"""Read-only provenance and progress checks for the broad stage-1 source survey.

Does not infer semantic coverage from source acquisition or documentation.
"""
import base64
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLOTS = {
    'gameplay_mappings', 'functional_actions', 'main_interactions',
    'ongoing_relationships', 'same_instance_changes', 'main_state_categories',
    'inputs_outputs_consumption', 'space_and_persistence', 'time_and_timing',
    'score_triggers', 'score_modifiers', 'structure', 'advancement',
    'difficulty', 'termination_and_penalties',
}


def check():
    evidence = json.loads((ROOT / 'sources/mechanics-stage1-survey.json').read_text())
    survey = json.loads((ROOT / 'games/mechanics/stage1-survey-notes.json').read_text())
    ledger = json.loads((ROOT / 'games/mechanics/stage1-targets.json').read_text())
    files = evidence['sources']
    ids = [s['source_id'] for s in files]
    assert len(ids) == len(set(ids)), 'duplicate source id'
    sources = {s['source_id']: s for s in files}
    texts = {}
    for s in files:
        assert s['payload_encoding'] == 'gzip+base64', 'unknown payload encoding'
        raw = gzip.decompress(base64.b64decode(s['payload_base64'], validate=True))
        assert len(raw) == s['byte_count'], 'byte count mismatch'
        assert hashlib.sha256(raw).hexdigest() == s['sha256'], 'source hash mismatch'
        if s['revision'] is not None:
            assert len(s['revision']) == 40 and all(c in '0123456789abcdef' for c in s['revision']), 'not pinned'
        for enc in (['iso2022_jp', 'utf-8-sig', 'cp932', 'latin-1']
                    if b'\x1b$' in raw else ['utf-8-sig', 'cp932', 'latin-1']):
            try:
                texts[s['source_id']] = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
    expected = set(evidence['scope_target_ids'])
    assert len(expected) == len(evidence['scope_target_ids']), 'duplicate scope target'
    routes = evidence['routes']
    assert len(routes) == len(expected) and {r['target_id'] for r in routes} == expected, 'source route coverage lost'
    notes = survey['notes']
    assert len(notes) == len(expected) and {n['target_id'] for n in notes} == expected, 'survey coverage lost'
    assert set(survey['batch_scope_target_ids']) == expected, 'survey scope mismatch'
    targets = {t['target_id']: t for t in ledger['candidates']}
    routes = {r['target_id']: r for r in routes}
    for n in notes:
        t = targets[n['target_id']]
        assert n['source_ids'] == routes[n['target_id']]['source_ids'], 'source bindings differ'
        assert set(n['source_ids']) <= sources.keys(), 'dangling source'
        # Notes retain the status at this initial survey. Later structured records may advance it.
        if n['stage1_status'] == 'started':
            assert t['stage1_status'] in {'started', 'required_items_incomplete', 'required_items_confirmed'}, 'ledger regressed'
            if t['stage1_status'] != 'started':
                assert t['record_paths'], 'source-only candidate promoted without records'
        else:
            assert n['stage1_status'] == t['stage1_status'], 'classification/route change needs a dated note'
        assert n['required_slot_review'] == 'not_completed' and n['second_read'] == 'not_completed', 'unreviewed scope promoted'
        assert n['atlas_profile_status'] == 'not_assessed', 'source-only profile promoted'
        if n['review_scope'] == 'source_acquisition_only':
            assert n['stage1_status'] == 'started' and not n['observations'], 'acquisition counted as semantic research'
        elif n['review_scope'] == 'source_route_search':
            assert n['stage1_status'] == 'source_unavailable' and not n['source_ids'], 'missing route promoted'
        elif n['review_scope'] == 'classification_documentation_read':
            assert n['stage1_status'] == 'out_of_scope' and n['observations'], 'unsupported exclusion'
        else:
            assert n['review_scope'] == 'initial_documentation_read' and n['observations'], 'unsupported review scope'
        for observation in n['observations']:
            assert observation['status'] == 'explicit' and observation['observation_kind'] == 'documented', 'document treated as implementation'
            selected = observation.get('source_ids', [observation.get('source_id')])
            assert all(s in sources for s in selected), 'dangling observation source'
            if 'literal_text' in observation and observation['location'] == 'description assignment':
                assert observation['literal_text'] in texts[observation['source_id']], 'literal differs from source'
        for review in n.get('subsequent_reviews', []):
            assert review['review_scope'] in {'complete_game_update_source_read', 'continuation_documentation_read'}, 'unknown continuation scope'
            is_code = review['review_scope'] == 'complete_game_update_source_read'
            assert review['status'] == 'explicit' and review['observation_kind'] == ('implemented' if is_code else 'documented'), 'unknown continuation evidence'
            selected = set(review['source_ids'])
            assert selected and selected <= set(n['source_ids']), 'unbound continuation source'
            if is_code:
                assert any(sources[s]['kind'] == 'source_code' for s in selected), 'implementation read without code'
            else:
                assert all(sources[s]['kind'] != 'source_code' for s in selected), 'documentation review bound to implementation'
            assert review['atlas_profile_status'] == 'not_assessed', 'unstructured notes promoted to profile'
            slots = review['required_slots']
            assert len(slots) == len(SLOTS) and {s['name'] for s in slots} == SLOTS, 'continuation slot omitted/duplicated'
            for slot in slots:
                assert slot['status'] == 'read_unstructured' and slot['observation'], 'notes treated as structured coverage'
                assert set(slot['source_ids']) <= selected and slot['source_ids'], 'unbound slot evidence'
                assert slot['locations'], 'slot source location missing'
            assert review['remaining_work'], 'unfinished structuring hidden'
    return len(files), len(notes)


if __name__ == '__main__':
    files, notes = check()
    print(f'check-stage1-survey: OK — {notes} candidate routes; {files} hashed sources; no completion certification')
