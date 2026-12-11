#!/usr/bin/env python3
"""Keep the hand-maintained ledgers in step with the catalog and with re-read records.

Catalog (every run): a catalog work that the chronology does not cover gets a release record with an unknown date
(the year is the author's call); a catalog work that the stage-1 target ledger does not cover gets a not_started
candidate and an addition_history entry; the placement CSV is regenerated; the ledger's "data row" locations and
seed hashes are refreshed. Works that left the catalog, or changed title or link (and so their work ID), are only
reported: removing or re-pointing them is a decision for a person.

Records (--reviewed PATH ...): after re-reading a changed record against its sources, refresh its record_sha256 and
the record_ids of its slots in stage1-checks.json. Without --reviewed, stale reviews are only reported, so a record
change never passes as reviewed by accident.

Without --write nothing is written. Exit 0 when nothing is left to decide, 3 when something is reported
(2 stays the usage-error code of Python and argparse).
"""
import argparse
import csv
import datetime
import hashlib
import importlib.util
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = 'sources/abagames_games.csv'
CHRONOLOGY = 'games/chronology.csv'
PLACEMENT = 'sources/game-chronology-placement.csv'
TARGETS = 'games/mechanics/stage1-targets.json'
CHECKS = 'games/mechanics/stage1-checks.json'
UNKNOWN_BASIS = '公開年月は未確認。カタログへの追加時にsync-ledgers.pyが加えた行。公開年は著者が決める。'


def work_id(title, link_url):
    return hashlib.sha256((title + '\0' + link_url).encode()).hexdigest()[:16]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def csv_text(fields, rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=fields)  # the ledgers use the csv module's CRLF line ends
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def read(path):
    with Path(path).open(encoding='utf-8', newline='') as f:
        return f.read()


def json_text(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + '\n'


def pointer(data, path):
    for part in path[1:].split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        data = data[int(part)] if isinstance(data, list) else data[part]
    return data


def item_ids(record, selection):
    """IDs of the items a slot selects, or None when the selection is not a list of items with IDs."""
    try:
        value = pointer(record, selection[0])
    except (KeyError, IndexError, ValueError):
        return None
    if isinstance(value, list) and value and all(isinstance(x, dict) and 'id' in x for x in value):
        return [x['id'] for x in value]
    return None


class Sync:
    def __init__(self, root, today):
        self.root, self.today = Path(root), today
        self.files = {}      # relative path -> new text
        self.notes = []      # what changed
        self.problems = []   # what a person has to decide

    def path(self, rel):
        return self.root / rel

    def text(self, rel):
        return self.files[rel] if rel in self.files else read(self.path(rel))

    def put(self, rel, text):
        if text != read(self.path(rel)):
            self.files[rel] = text

    def catalog(self):
        _, rows = read_csv(self.path(CATALOG))
        return [(work_id(r['title'], r['link_url']), r) for r in rows]

    def chronology(self, catalog):
        fields, rows = read_csv(self.path(CHRONOLOGY))
        ids = {wid for wid, _ in catalog}
        covered = {r['work_id'] for r in rows if r['catalog_member'] == 'true'}
        for wid in sorted(covered - ids):
            title = next(r['title'] for r in rows if r['work_id'] == wid)
            self.problems.append('chronology: %s (%s) is no longer in the catalog; remove its rows or mark them '
                                 'catalog_member=false' % (title, wid))
        added, new_rows = [], []
        for wid, entry in catalog:
            if wid in covered:
                continue
            new_rows.append({'record_id': wid + ':release', 'work_id': wid, 'title': entry['title'],
                         'platform_name': entry['platform_name'], 'link_url': entry['link_url'],
                         'catalog_member': 'true', 'event_kind': 'release', 'date_start': '', 'date_end': '',
                         'precision': 'unknown', 'certainty': 'unknown', 'evidence_kind': '', 'source_url': '',
                         'kb_path': '', 'kb_status': '', 'basis': UNKNOWN_BASIS, 'updated': self.today})
            added.append(entry['title'])
        if added:
            # Append only: the existing rows keep their bytes (the file mixes CRLF and LF line ends).
            text = read(self.path(CHRONOLOGY))
            end = '\r\n' if text.endswith('\r\n') else '\n'
            if not text.endswith('\n'):
                text += end
            body = csv_text(fields, new_rows).split('\r\n', 1)[1]  # drop the header
            self.notes.append('chronology: added a release record with an unknown year for %s' % ', '.join(added))
            self.put(CHRONOLOGY, text + body.replace('\r\n', end))

    def placement(self):
        spec = importlib.util.spec_from_file_location('placement_export',
                                                      ROOT / 'scripts/export-game-chronology-placement.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / 'chronology.csv'
            with ledger.open('w', encoding='utf-8', newline='') as f:
                f.write(self.text(CHRONOLOGY))
            out = Path(tmp) / 'placement.csv'
            module.export(self.path(CATALOG), ledger, out)
            self.put(PLACEMENT, read(out))
        if PLACEMENT in self.files:
            self.notes.append('placement: regenerated %s' % PLACEMENT)

    def targets(self, catalog):
        ledger = json.loads(self.text(TARGETS))
        row = {wid: n for n, (wid, _) in enumerate(catalog, 1)}
        known = {i for t in ledger['candidates'] for i in t['catalog_work_ids']}
        for t in ledger['candidates']:
            gone = [i for i in t['catalog_work_ids'] if i not in row]
            if gone:
                self.problems.append('targets: %s refers to %s, no longer in the catalog (a removal or a changed '
                                     'title/link); decide how to re-point or retire it' % (t['target_id'], ', '.join(gone)))
        added = []
        for wid, entry in catalog:
            if wid in known:
                continue
            target_id = 'catalog-' + wid
            ledger['candidates'].append({
                'target_id': target_id, 'title': entry['title'], 'catalog_work_ids': [wid],
                'platform': entry['platform_name'], 'locator': entry['link_url'], 'identity_status': 'unreviewed',
                'kind': 'classification_pending', 'stage1_status': 'not_started', 'game_id': None,
                'record_paths': [],
                'basis': [{'path': CATALOG, 'location': 'data row %d' % row[wid]}, {'path': PLACEMENT, 'location': wid}],
                'stop_reason': None})
            added.append(target_id)
        if added:
            titles = ', '.join(e['title'] for w, e in catalog if 'catalog-' + w in added)
            ledger['addition_history'].append({
                'date': self.today, 'action': 'カタログ追加%d行を反映' % len(added),
                'reason': 'カタログCSVに加わった作品（%s）を、sync-ledgers.pyが未着手の候補として加えた。'
                          '調査を始めるときにstage1_statusを進める。' % titles,
                'target_ids': added})
            self.notes.append('targets: added not_started candidates %s' % ', '.join(added))
        moved = 0
        for t in ledger['candidates']:
            for b in t['basis']:
                if b.get('path') == CATALOG:
                    location = ', '.join('data row %d' % row[i] for i in t['catalog_work_ids'] if i in row)
                    if location and b['location'] != location:
                        b['location'] = location
                        moved += 1
        if moved:
            self.notes.append('targets: renumbered %d catalog data-row locations' % moved)
        self.put(TARGETS, json_text(ledger))

    def seeds(self):
        ledger = json.loads(self.text(TARGETS))
        changed = []
        for seed in ledger['seed_files']:
            data = self.text(seed['path']).encode('utf-8') if seed['path'] in self.files else self.path(seed['path']).read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            if seed['sha256'] != digest:
                seed['sha256'] = digest
                changed.append(seed['path'])
        if changed:
            self.notes.append('targets: refreshed seed hashes of %s' % ', '.join(changed))
            self.put(TARGETS, json_text(ledger))

    def reviews(self, reviewed):
        checks = json.loads(self.text(CHECKS))
        known = {v['record_path'] for v in checks['variants']}
        for rel in reviewed:
            if rel not in known:
                self.problems.append('checks: %s is not in %s' % (rel, CHECKS))
        for v in checks['variants']:
            path = self.path(v['record_path'])
            record = json.loads(read(path))
            stale = sha256(path) != v['record_sha256']
            mismatched = []
            for g in v['groups']:
                for s in g['slots']:
                    ids = item_ids(record, s['selection'])
                    if ids is not None and s['record_ids'] and set(s['record_ids']) != set(ids):
                        mismatched.append((s, ids))
            if not stale and not mismatched:
                continue
            if v['record_path'] in reviewed:
                v['record_sha256'] = sha256(path)
                for s, ids in mismatched:
                    s['record_ids'] = ids
                self.notes.append('checks: %s refreshed (hash%s)' % (
                    v['record_path'], ', record_ids of ' + ', '.join(s['name'] for s, _ in mismatched) if mismatched else ''))
            else:
                what = (['record_sha256'] if stale else []) + ['record_ids of ' + s['name'] for s, _ in mismatched]
                self.problems.append('checks: %s changed (%s); re-read it against its sources, then pass '
                                     '--reviewed %s' % (v['record_path'], ', '.join(what), v['record_path']))
        self.put(CHECKS, json_text(checks))

    def run(self, reviewed=()):
        catalog = self.catalog()
        self.chronology(catalog)
        self.placement()
        self.targets(catalog)
        self.seeds()
        self.reviews(set(reviewed))
        return self

    def write(self):
        for rel, text in self.files.items():
            with self.path(rel).open('w', encoding='utf-8', newline='') as f:
                f.write(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--write', action='store_true', help='write the changes (default: report only)')
    parser.add_argument('--reviewed', nargs='*', default=[], metavar='RECORD',
                        help='record paths (as in stage1-checks.json) re-read after a change')
    parser.add_argument('--date', default=datetime.date.today().isoformat(),
                        help='date for new ledger entries (default: today)')
    args = parser.parse_args()
    sync = Sync(ROOT, args.date).run(args.reviewed)
    if args.write:
        sync.write()
    for line in sync.notes:
        print(('' if args.write else 'would change: ') + line)
    for line in sync.problems:
        print('decide: ' + line)
    if not sync.notes and not sync.problems:
        print('ledgers: in step with the catalog and the records')
    sys.exit(3 if sync.problems else 0)


if __name__ == '__main__':
    main()
