"""Regenerate the derived map from the catalog CSV, after bringing the ledgers in step (sync-ledgers.py)."""
import argparse,functools,http.server,json,os,subprocess,sys,threading,fcntl
from pathlib import Path
root=Path(__file__).resolve().parents[1]
project=root
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--snapshot',required=True,help='CSV collection date, YYYY-MM-DD')
parser.add_argument('--refresh-colors',action='store_true',help='Download and analyze all images again, including unchanged URLs')
parser.add_argument('--retry-unavailable',action='store_true',help='Retry unavailable image colors')
args=parser.parse_args()
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass

with (project/'docs/data/.update.lock').open('w') as lock:
    try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:sys.exit('Another update is already running')
    ledgers=['games/chronology.csv','sources/game-chronology-placement.csv','games/mechanics/stage1-targets.json']
    backups={p:p.read_bytes() if p.exists() else None for p in [project/'docs/data/works.json',project/'docs/data/colors.json',*(project/l for l in ledgers)]}
    server=None
    try:
        # New catalog works get an unknown-year chronology record and a not_started target; removals and changed
        # titles/links are only reported (exit 3), so the map still updates and the checks show what to decide.
        sync=subprocess.run([sys.executable,str(project/'scripts/sync-ledgers.py'),'--write'])
        if sync.returncode not in (0,3):raise subprocess.CalledProcessError(sync.returncode,sync.args)
        subprocess.run([sys.executable,str(project/'scripts/build-data.py'),'--snapshot',args.snapshot],check=True)
        server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(QuietHandler,directory=str(root/'docs')))
        threading.Thread(target=server.serve_forever,daemon=True).start()
        env=os.environ.copy();env['STAR_MAP_URL']=f'http://127.0.0.1:{server.server_port}/'
        flags=[]
        if args.refresh_colors:flags.append('--refresh')
        if args.retry_unavailable:flags.append('--retry-unavailable')
        subprocess.run(['node',str(project/'scripts/build-colors.cjs'),*flags],env=env,check=True)
        works=json.loads((project/'docs/data/works.json').read_text());colors=json.loads((project/'docs/data/colors.json').read_text())
        entries=works['works'];palette=colors['colors']
        if colors['catalog_sha256']!=works['sha256'] or set(palette)!={w['id'] for w in entries}:raise ValueError('Catalog/color mismatch')
        for w in entries:
            c=palette[w['id']]
            if c['source_url']!=w['image_url'] or c['status'] not in ('extracted','monochrome','unavailable'):raise ValueError('Invalid color record')
        for file in ('app.js','layout.js','colors.js'):
            subprocess.run(['node','--check',str(project/'docs'/file)],check=True)
        print(f"Updated: {len(entries)} entries, {len({w['platform_name'] for w in entries})} categories. Reload the map.",flush=True)
    except BaseException:
        for p,data in backups.items():
            if data is not None:p.write_bytes(data)
            elif p.exists():p.unlink()
        raise
    finally:
        if server:server.shutdown();server.server_close()
