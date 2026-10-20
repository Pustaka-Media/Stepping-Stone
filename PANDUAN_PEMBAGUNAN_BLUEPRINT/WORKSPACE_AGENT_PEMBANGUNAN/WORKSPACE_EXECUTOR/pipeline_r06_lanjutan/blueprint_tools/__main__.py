"""CLI terisolasi untuk sumber authored R06,tidak mengganti CLI R02."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import bangun_r06_lanjutan as b
if len(sys.argv)!=3 or sys.argv[1]!='run':raise SystemExit('usage: python3 -m blueprint_tools run SPEC')
p=Path(sys.argv[2]).resolve();s=json.loads(p.read_text());ss=b.specs();b.protected();b.check(ss)
assert s in ss and p==b.D/f'spec_buku_{s["number"]}.json','foreign/modified spec rejected'
(b.ROOT/s['target']).write_text(b.render(s));print('run',s['number'],b.sha(b.ROOT/s['target']))
