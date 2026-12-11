#!/usr/bin/env python3
"""Snapshot source files of a game at a pinned Git commit into the stage-1 survey.

This is the one mechanical step of adding a game to the Mechanics view: it stores the exact bytes the
record will cite, so later checks never depend on the network or a local clone. Everything after it (the
code-read review, the typed record, the checks entry, the registry and the target ledger) is written by hand;
see AGENTS.md ("Adding a work").

Reads files with `git show <revision>:<path>` from a local clone; never fetches. Updates, when --write is given:
  sources/mechanics-stage1-survey.json   sources (new ids only), the target's route, scope_target_ids,
                                         continuation_acquisition_attempts
  games/mechanics/stage1-survey-notes.json   batch_scope_target_ids and the target's note source_ids
                                         (a new target gets a source_acquisition_only note)
A source id is s-<sha256("<url>@<revision>:<path>")[:20]>, as in the existing snapshot. An id that already
exists is reused if its bytes agree and is an error otherwise. Without --write it only reports.

  python3 scripts/add-survey-sources.py --target-id catalog-<work_id> --title TITLE --locator PLAY_URL \\
    --repo-url https://github.com/abagames/REPO --repo-dir /path/to/clone --revision <40-hex commit> \\
    --date YYYY-MM-DD PATH [PATH ...] [--kind source_code|documentation] [--write]
"""
import argparse
import base64
import gzip
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SURVEY = ROOT / 'sources/mechanics-stage1-survey.json'
NOTES = ROOT / 'games/mechanics/stage1-survey-notes.json'
ORIGIN = 'named Git commit or commit archive'


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--target-id', required=True, help='catalog-<work_id> for a catalog row')
    p.add_argument('--title', required=True)
    p.add_argument('--locator', required=True, help='the catalog link_url (play or detail page)')
    p.add_argument('--repo-url', required=True)
    p.add_argument('--repo-dir', required=True, type=Path)
    p.add_argument('--revision', required=True)
    p.add_argument('--date', required=True, help='acquisition date, YYYY-MM-DD')
    p.add_argument('--kind', default='source_code', choices=['source_code', 'documentation', 'document'])
    p.add_argument('--write', action='store_true')
    p.add_argument('paths', nargs='+')
    a = p.parse_args()
    if not re.fullmatch(r'[0-9a-f]{40}', a.revision):
        sys.exit('--revision must be a full 40-character commit hash')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', a.date):
        sys.exit('--date must be YYYY-MM-DD')

    survey = json.loads(SURVEY.read_text(encoding='utf-8'))
    notes = json.loads(NOTES.read_text(encoding='utf-8'))
    existing = {s['source_id']: s for s in survey['sources']}
    ids, added = [], 0
    for path in a.paths:
        raw = subprocess.run(['git', '-C', str(a.repo_dir), 'show', f'{a.revision}:{path}'],
                             check=True, capture_output=True).stdout
        sid = 's-' + hashlib.sha256(f'{a.repo_url}@{a.revision}:{path}'.encode()).hexdigest()[:20]
        digest = hashlib.sha256(raw).hexdigest()
        if sid in existing:
            if existing[sid]['sha256'] != digest:
                sys.exit(f'{path}: {sid} exists with different bytes')
        else:
            source = {'source_id': sid, 'url': a.repo_url, 'revision': a.revision, 'path': path, 'kind': a.kind,
                      'sha256': digest, 'byte_count': len(raw), 'payload_encoding': 'gzip+base64',
                      'acquisition_origin': ORIGIN,
                      'payload_base64': base64.b64encode(gzip.compress(raw, mtime=0)).decode()}
            survey['sources'].append(source)
            existing[sid] = source
            added += 1
        ids.append(sid)
        print(f'{sid}  {len(raw):>8} bytes  {path}')

    route = next((r for r in survey['routes'] if r['target_id'] == a.target_id), None)
    if route is None:
        route = {'target_id': a.target_id, 'title': a.title, 'locator': a.locator, 'source_ids': [],
                 'problems': [], 'catalog_locator': a.locator}
        survey['routes'].append(route)
    route['source_ids'] += [s for s in ids if s not in route['source_ids']]
    if a.target_id not in survey['scope_target_ids']:
        survey['scope_target_ids'].append(a.target_id)
    survey['continuation_acquisition_attempts'].append(
        {'target_id': a.target_id, 'url': a.repo_url, 'retrieved_at': a.date, 'status': 'acquired',
         'source_ids': ids})

    note = next((n for n in notes['notes'] if n['target_id'] == a.target_id), None)
    if note is None:
        note = {'target_id': a.target_id, 'reviewed_at': a.date, 'source_ids': [],
                'review_scope': 'source_acquisition_only', 'observations': [], 'stage1_status': 'started',
                'required_slot_review': 'not_completed', 'second_read': 'not_completed',
                'atlas_profile_status': 'not_assessed', 'execution': 'not_attempted', 'source_route_problems': [],
                'remaining_work': ['資料の取得・入口確認まで。8カテゴリ/15slotの主要効果の構造化と第二読は後続のreviewに記録。']}
        notes['notes'].append(note)
    note['source_ids'] = list(route['source_ids'])
    if a.target_id not in notes['batch_scope_target_ids']:
        notes['batch_scope_target_ids'].append(a.target_id)

    print(f'{added} new, {len(ids) - added} already stored; route has {len(route["source_ids"])} sources')
    if a.write:
        dump(SURVEY, survey)
        dump(NOTES, notes)
        print('written; run python3 scripts/check-stage1-survey.py')
    else:
        print('dry run; add --write to save')


if __name__ == '__main__':
    main()
