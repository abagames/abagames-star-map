import argparse,csv,json,hashlib,importlib.util,tempfile
from datetime import date
from pathlib import Path
root=Path(__file__).resolve().parents[1]

def build(source,output,snapshot):
    date.fromisoformat(snapshot)
    with source.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        required={'title','image_url','link_url','link_type','platform_name'}
        if not required.issubset(reader.fieldnames or []):raise ValueError('CSV is missing required columns')
        rows=list(reader)
    if not rows:raise ValueError('CSV has no entries')
    for i,r in enumerate(rows,2):
        if not r['title'] or not r['platform_name']:raise ValueError(f'Row {i}: title and platform_name are required')
        if r['link_type'] not in ('play','detail'):raise ValueError(f'Row {i}: invalid link_type')
        for key in ('image_url','link_url'):
            if not (r[key]=='undefined' or r[key].startswith(('https://','http://'))):raise ValueError(f'Row {i}: invalid {key}; use undefined for missing URLs')
        r['id']=hashlib.sha256((r['title']+'\0'+r['link_url']).encode()).hexdigest()[:16]
    if len({r['id'] for r in rows})!=len(rows):raise ValueError('Duplicate title/link pairs')
    # Reuse the ledger's precedence and conflict checks; never edit the KB CSVs.
    spec=importlib.util.spec_from_file_location('placement_export',root/'scripts/export-game-chronology-placement.py')
    placement=importlib.util.module_from_spec(spec);spec.loader.exec_module(placement)
    with tempfile.TemporaryDirectory() as tmp:
        dates=placement.export(source,root/'games/chronology.csv',Path(tmp)/'placement.csv')
    by_id={r['work_id']:r for r in dates}
    for r in rows:
        d=by_id[r['id']]
        r['chronology']={k:d[k] for k in ('date_start','date_end','precision','placement_basis','certainty','annotation','source_url','basis')}
    label=str(source.relative_to(root)) if source.is_relative_to(root) else str(source)
    payload={'snapshot':snapshot,'source':label,'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'works':rows}
    output.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    print(f'Generated {len(rows)} entries ({snapshot})',flush=True)
    return payload

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,default=root/'sources/abagames_games.csv')
    parser.add_argument('--output',type=Path,default=root/'docs/data/works.json')
    parser.add_argument('--snapshot',required=True,help='CSV collection date, YYYY-MM-DD')
    args=parser.parse_args();build(args.source.resolve(),args.output.resolve(),args.snapshot)
