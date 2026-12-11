#!/usr/bin/env python3
"""Export a dated placement view without rewriting the hand-maintained ledger.

Original-release records take precedence. Revised-edition estimates are a
labelled fallback, followed by provisional placement estimates; other events do not fill them.
"""
import argparse
import csv
import hashlib
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FIELDS = ['work_id','title','platform_name','link_url','date_start','date_end','precision',
          'placement_basis','certainty','record_id','source_url','annotation','basis']
QUALITY = {'author_reported':0,'adopted':1,'documented':2,'inferred':3}
PRECISION = {'day':0,'month':1,'year':2,'range':3}

def choose(records):
    candidates = [r for r in records if r['date_start'] and r['certainty'] in QUALITY]
    if not candidates:
        return None
    best = min(QUALITY[r['certainty']] for r in candidates)
    candidates = [r for r in candidates if QUALITY[r['certainty']]==best]
    if all(r['event_kind']=='placement_estimate' for r in candidates):
        # A work-specific displayed date is stronger than a cohort placeholder.
        evidence_rank = {'archive_display_year':0, 'git_snapshot_year':0, 'author_authorized_cohort_placement':1}
        rank = min(evidence_rank.get(r['evidence_kind'],1) for r in candidates)
        candidates = [r for r in candidates if evidence_rank.get(r['evidence_kind'],1)==rank]
    # Refuse contradictory intervals rather than silently resolve a conflict.
    def bounds(r):
        def expand(s, end):
            from calendar import monthrange
            if len(s)==4:
                return s+('-12-31' if end else '-01-01')
            if len(s)==7:
                y,m=map(int,s.split('-'))
                return s+f'-{monthrange(y,m)[1] if end else 1:02d}'
            return s
        return expand(r['date_start'],False),expand(r['date_end'],True)
    intervals = [bounds(r) for r in candidates]
    if max(x[0] for x in intervals)>min(x[1] for x in intervals):
        raise ValueError('Conflicting chronology records: '+', '.join(r['record_id'] for r in candidates))
    return min(candidates,key=lambda r:(PRECISION[r['precision']],r['record_id']))

def export(catalog, ledger, output):
    works = list(csv.DictReader(catalog.open(encoding='utf-8-sig',newline='')))
    records = list(csv.DictReader(ledger.open(encoding='utf-8-sig',newline='')))
    by_work = {}
    for r in records:
        by_work.setdefault(r['work_id'],[]).append(r)
    result = []
    for work in works:
        wid = hashlib.sha256((work['title']+'\0'+work['link_url']).encode()).hexdigest()[:16]
        evidence = by_work.get(wid,[])
        row = choose([r for r in evidence if r['event_kind']=='release'])
        kind = 'release' if row else 'unknown'
        if row is None:
            row = choose([r for r in evidence if r['event_kind']=='revision_release'])
            if row:
                kind = 'revised_edition'
        if row is None:
            row = choose([r for r in evidence if r['event_kind']=='placement_estimate'])
            if row:
                kind = 'provisional'
        item = dict(work_id=wid,**{k:work[k] for k in ('title','platform_name','link_url')})
        for key in ('date_start','date_end','precision','certainty','record_id','source_url','basis'):
            item[key] = row[key] if row else ('unknown' if key in ('precision','certainty') else '')
        item['placement_basis'] = kind
        if kind=='provisional':
            item['annotation'] = '(inferred) Provisional placement year; original release year unconfirmed.'
        elif kind=='revised_edition':
            item['annotation'] = ('(inferred) Original release year unknown; using revised edition '
                                  'source-addition year for placement.')
        elif kind=='release':
            item['annotation'] = (('(inferred) Release period estimate.' if row['precision']=='range'
                                   else '(inferred) Release year estimate.') if row['certainty']=='inferred'
                                  else 'Release date recorded in the source.')
        else:
            item['annotation'] = 'Release year unknown.'
        result.append(item)
    with output.open('w',encoding='utf-8',newline='') as stream:
        writer = csv.DictWriter(stream,fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(result)
    print(f"{len(result)} placements: {dict(Counter(r['placement_basis'] for r in result))}")
    return result

if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--catalog',type=Path,default=ROOT/'sources/abagames_games.csv')
    p.add_argument('--ledger',type=Path,default=ROOT/'games/chronology.csv')
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    export(a.catalog,a.ledger,a.output)
