#!/usr/bin/env python3
"""Validate the hand-maintained chronology; never rewrite its records."""
import argparse,csv,hashlib,re,sys
from collections import Counter
from datetime import date
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
KB_ORIGIN=set(__import__('json').loads((ROOT/'sources/kb-origin-paths.json').read_text())['paths'])
FIELDS='record_id work_id title platform_name link_url catalog_member event_kind date_start date_end precision certainty evidence_kind source_url kb_path kb_status basis updated'.split()

def work_id(title,url):return hashlib.sha256((title+'\0'+url).encode()).hexdigest()[:16]
def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
    return fields,rows

def valid_partial(value):
    if not re.fullmatch(r'\d{4}(?:-\d{2}(?:-\d{2})?)?',value):raise ValueError('invalid date')
    return date.fromisoformat(value+'-01-01' if len(value)==4 else value+'-01' if len(value)==7 else value)

def validate(chronology,catalog):
    fields,rows=read(chronology);_,catalog_rows=read(catalog);errors=[]
    if fields!=FIELDS:errors.append('CSV columns do not match the documented schema')
    if not rows:errors.append('Chronology has no records')
    entries={work_id(r['title'],r['link_url']):r for r in catalog_rows};covered=set();seen=set();identities={};catalog_flags={}
    for line,r in enumerate(rows,2):
        prefix=f'{chronology.name}:{line}: '
        def fail(message):errors.append(prefix+message)
        if set(r)!=set(FIELDS) or any(v is None for v in r.values()):fail('malformed CSV row');continue
        wid=r['work_id'];identity=(r['title'],r['platform_name'],r['link_url'])
        if wid!=work_id(r['title'],r['link_url']):fail('work_id does not match title/link_url')
        if wid in identities and identities[wid]!=identity:fail('work_id collision between different works')
        identities[wid]=identity
        if not r['record_id'].startswith(wid+':') or r['record_id'] in seen:fail('invalid or duplicate record_id')
        seen.add(r['record_id'])
        if r['catalog_member'] not in ('true','false'):fail('catalog_member must be true or false')
        if wid in catalog_flags and catalog_flags[wid]!=r['catalog_member']:fail('inconsistent catalog membership across records')
        catalog_flags[wid]=r['catalog_member']
        if r['catalog_member']=='true':
            if wid not in entries:fail('catalog member is absent from the current catalog')
            elif identity!=(entries[wid]['title'],entries[wid]['platform_name'],entries[wid]['link_url']):fail('catalog identity mismatch')
            else:covered.add(wid)
        elif wid in entries:fail('supplementary entry now matches the catalog; update membership')
        if r['event_kind'] not in ('release','announcement','source_addition','activity','publication','archive_observation','revision_release','placement_estimate'):fail('invalid event_kind')
        if r['event_kind']=='placement_estimate' and r['certainty']!='inferred':fail('placement_estimate must remain inferred')
        if r['certainty'] not in ('author_reported','adopted','documented','inferred','unverified','unknown'):fail('invalid certainty')
        start,end=r['date_start'],r['date_end']
        if r['certainty']=='unknown':
            if start or end or r['precision']!='unknown':fail('unknown must have empty dates and unknown precision')
        else:
            try:
                a,b=valid_partial(start),valid_partial(end)
                if a>b:fail('date_start is after date_end')
                precision='range' if start!=end else {4:'year',7:'month',10:'day'}[len(start)]
                if r['precision']!=precision:fail('precision does not match dates')
            except (ValueError,KeyError):fail('invalid date_start/date_end')
            if not r['evidence_kind'] or not r['basis'] or not(r['source_url'] or r['kb_path']):fail('dated record needs evidence and source')
        for label in ('inferred','unverified'):
            if r['certainty']==label and '('+label+')' not in r['basis']:fail('missing ('+label+') label')
        if r['source_url'] and not r['source_url'].startswith(('https://','http://')):fail('invalid source_url')
        if r['link_url']!='undefined' and not r['link_url'].startswith(('https://','http://')):fail('invalid link_url')
        if r['kb_path']:
            file=(ROOT/r['kb_path'].split('#',1)[0]).resolve()
            # Paths in sources/kb-origin-paths.json are pages of the knowledge base this repository was split from.
            if r['kb_path'].split('#',1)[0] not in KB_ORIGIN and (not file.is_relative_to(ROOT) or not file.is_file()):fail('KB source does not exist')
            if r['kb_status'] not in ('stub','draft','done'):fail('invalid reference-time kb_status')
        elif r['kb_status']:fail('kb_status has no kb_path')
        try:date.fromisoformat(r['updated'])
        except ValueError:fail('invalid updated date')
    for wid in sorted(set(entries)-covered):errors.append('Missing catalog work: '+entries[wid]['title']+' / '+entries[wid]['platform_name'])
    return errors,rows

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chronology',type=Path,default=ROOT/'games/chronology.csv')
    parser.add_argument('--catalog',type=Path,default=ROOT/'sources/abagames_games.csv')
    args=parser.parse_args()
    errors,rows=validate(args.chronology,args.catalog)
    if errors:
        print('\n'.join(errors));sys.exit(1)
    dated={r['work_id'] for r in rows if r['date_start']}
    print(f"chronology: OK — {len(rows)} records, {len({r['work_id'] for r in rows})} works, {len(dated)} with date evidence; "+str(dict(Counter(r['certainty'] for r in rows))))
