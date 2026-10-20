"""CLI produksi terisolasi19–22; bukan pengganti package R02 di parent workspace."""
import argparse,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import bangun_r04_lanjutan as b

def main():
 p=argparse.ArgumentParser();p.add_argument('command',choices=['run','validate']);p.add_argument('spec',type=Path);a=p.parse_args()
 b.protected();ss=b.specs();b.check(ss);s=json.loads(a.spec.read_text());assert s in ss
 target=b.ROOT/s['target'];text=b.render(s)
 if a.command=='run':target.write_text(text)
 else:assert target.read_text()==text
 print(a.command,s['number'],b.sha(target))
if __name__=='__main__':main()
