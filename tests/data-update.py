import importlib.util,tempfile,csv,json
from pathlib import Path
project=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('build_data',project/'scripts/build-data.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
with tempfile.TemporaryDirectory() as tmp:
    src=Path(tmp)/'catalog.csv';out=Path(tmp)/'works.json'
    rows=[dict(title='A',image_url='undefined',link_url='undefined',link_type='detail',platform_name='new_console')]
    def write():
        with src.open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    write();one=module.build(src,out,'2026-10-07');assert len(one['works'])==1
    rows.append(dict(rows[0],title='B'));write();two=module.build(src,out,'2026-10-08');assert len(two['works'])==2 and two['sha256']!=one['sha256'];assert two['works'][0]['id']==one['works'][0]['id']
    rows.pop(0);write();three=module.build(src,out,'2026-10-09');assert len(three['works'])==1 and three['works'][0]['title']=='B'
    rows.append(rows[0]);write()
    try:module.build(src,out,'2026-10-09')
    except ValueError:pass
    else:raise AssertionError('Duplicate entry accepted')
    assert json.loads(out.read_text())['works'][0]['title']=='B'
print('PASS: CSV additions, removals, dates, stable IDs, duplicate rejection')
