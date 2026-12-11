"""sync-ledgers.py on a copy of the ledgers: an added work, a removed work, and a changed record."""
import csv
import importlib.util
import json
import shutil
import tempfile
from pathlib import Path

project = Path(__file__).resolve().parents[1]


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, project / 'scripts' / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sync = load('sync_ledgers', 'sync-ledgers.py')
chronology = load('check_chronology', 'check-game-chronology.py')
RECORD = 'games/mechanics/parallaxia/web-de55229d-standard.json'


def setup(tmp):
    for rel in (sync.CATALOG, sync.CHRONOLOGY, sync.PLACEMENT, sync.TARGETS, RECORD):
        (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(project / rel, tmp / rel)
    checks = json.loads((project / sync.CHECKS).read_text())
    checks['variants'] = [v for v in checks['variants'] if v['record_path'] == RECORD]
    (tmp / sync.CHECKS).write_text(sync.json_text(checks))


with tempfile.TemporaryDirectory() as name:
    tmp = Path(name)
    setup(tmp)
    before = {rel: (tmp / rel).read_bytes() for rel in (sync.CHRONOLOGY, sync.TARGETS, sync.CHECKS)}

    # In step: nothing to write.
    s = sync.Sync(tmp, '2026-01-01').run()
    assert not s.files and not s.problems, (s.notes, s.problems)

    # An added work: an unknown-year release record, a not_started target, fresh seeds; existing bytes kept.
    with (tmp / sync.CATALOG).open('a', newline='') as f:
        csv.writer(f).writerow(['NEW GAME', 'undefined', 'https://example.invalid/new/', 'play', 'browser'])
    s = sync.Sync(tmp, '2026-01-01').run()
    assert not s.problems, s.problems
    s.write()
    wid = sync.work_id('NEW GAME', 'https://example.invalid/new/')
    text = (tmp / sync.CHRONOLOGY).read_bytes()
    assert text.startswith(before[sync.CHRONOLOGY]) and text.count(b'\n') == before[sync.CHRONOLOGY].count(b'\n') + 1
    errors, _ = chronology.validate(tmp / sync.CHRONOLOGY, tmp / sync.CATALOG)
    assert not errors, errors
    ledger = json.loads((tmp / sync.TARGETS).read_text())
    target = next(t for t in ledger['candidates'] if t['target_id'] == 'catalog-' + wid)
    assert target['stage1_status'] == 'not_started' and target['catalog_work_ids'] == [wid]
    assert ledger['addition_history'][-1]['target_ids'] == ['catalog-' + wid]
    for seed in ledger['seed_files']:
        assert seed['sha256'] == sync.sha256(tmp / seed['path'])
    assert any(r['work_id'] == wid for r in csv.DictReader((tmp / sync.PLACEMENT).open(newline='')))
    s = sync.Sync(tmp, '2026-01-01').run()
    assert not s.files and not s.problems, 'a second run changes nothing'

    # A removed work is reported, never removed.
    rows = (tmp / sync.CATALOG).read_text().splitlines(keepends=True)
    (tmp / sync.CATALOG).write_text(''.join(rows[:1] + rows[2:]))
    s = sync.Sync(tmp, '2026-01-01').run()
    assert len([p for p in s.problems if 'no longer in the catalog' in p]) == 2, s.problems

    # A changed record is reported until it is passed as reviewed.
    setup(tmp)
    record = json.loads((tmp / RECORD).read_text())
    item = dict(record['interactions']['data']['items'][0], id='new-item')
    record['interactions']['data']['items'].append(item)
    (tmp / RECORD).write_text(sync.json_text(record))
    s = sync.Sync(tmp, '2026-01-01').run()
    assert len(s.problems) == 1 and 'record_ids of main_interactions' in s.problems[0], s.problems
    s = sync.Sync(tmp, '2026-01-01').run([RECORD])
    assert not s.problems, s.problems
    s.write()
    review = json.loads((tmp / sync.CHECKS).read_text())['variants'][0]
    assert review['record_sha256'] == sync.sha256(tmp / RECORD)
    slot = next(x for g in review['groups'] for x in g['slots'] if x['name'] == 'main_interactions')
    assert 'new-item' in slot['record_ids']

print('PASS: ledger sync adds works, reports removals and changed records, refreshes reviewed records')
