"""Pipeline terpisah R05; hanya Buku23–24. Render/parse bukan audit independen."""
import argparse
import hashlib
import html
import json
import re
from keterkaitan_r05 import check_graph
from pathlib import Path
W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_05_MODUL_KOMUTATIF_GEOMETRI_ALJABAR'
BOOKS=(23,24)
LABELS=['Tujuan','Poin bahasan','Definisi & notasi','Rumus & prosedur','Contoh & latihan','Batas & asumsi','Keterkaitan']
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def baseline():return json.loads((D/'baseline_pembangunan_r05.json').read_text())
def fields(n):
 b=baseline()['buku'][str(n)];cs=[]
 for ln,line in enumerate((D/f'field_brief_buku_{n}.txt').read_text().splitlines(),1):
  if not line.strip():continue
  a=[v.strip() for v in line.split('|')]
  if line.startswith('@ '):
   assert len(a)==3,(n,ln);cs.append({'title':a[0][2:],'note':a[1],'bounds':a[2],'units':[]})
  else:
   assert len(a)==10,(n,ln,len(a));title,role,goal,points,definition,procedure,example,bounds,links,note=a
   assert goal[0].islower();u={'id':f'B{n}-{len(cs):02}{chr(65+len(cs[-1]["units"]))}','title':title,'role':role,'note':note,'source_line':ln,'brief':dict(zip(LABELS,['Pembaca mampu '+goal+'.','; '.join('• '+x.strip() for x in points.split(';')),definition,procedure,example,bounds,links]))};cs[-1]['units'].append(u)
 return add_sources({'number':n,'title':b['title'],'target':b['target'],'original_bounds':b['bounds'],'metadata':{'level':'S1 GLOBAL','posisi':f'Aljabar — Rumpun05, Buku{n}','fokus':b['title'],'prasyarat':'Buku17–19: ring, ideal, quotient dan polynomial; Buku23: modul finite dan presentasi.' if n==24 else 'Grup abelian Buku12, ring/ideal/quotient Buku17–18, ruang vektor Buku09 sebagai pembanding.','konvensi':'R komutatif ber-1; modul unital; ring nol dan modul nol diizinkan. Domain/field nonnol. Prime dan primary proper.','jalur_inti':'Urutan Bab; fondasi menyediakan definisi, inti memuat derivasi, uji memeriksa witness atau batas theorem. Rujukan maju ditandai orientasi atau pekerjaan lanjutan, bukan pembenaran melingkar.','pengayaan':'Perbandingan skalar dan counterexample; tidak membuka lokalisasi, Tor/Ext atau geometri affine formal.','tujuan':[c['note'] for c in cs],'cakupan':[c['title'] for c in cs],'hasil_belajar':[[u['brief']['Tujuan'] for u in c['units']] for c in cs],'pola_evaluasi':'Proof dengan kuantor, certificate map/ideal dan counterexample; grid finite hanya cross-check.','batas_cakupan':b['bounds']},'chapters':cs})
def add_sources(s):
 s['metadata']['rujukan']='The Stacks Project, Commutative Algebra, commit a04446e57ec1fbc252a871afcec7752fb2807b14, bagian module-finite-type, Noetherian dan embedded-primes dibaca selektif. Definisi, konstruksi bebas dan proof elementer disusun lokal; primary decomposition existence/uniqueness diturunkan lokal, bukan dikutip dari algebra.tex. Dokumentasi Macaulay2 PrimaryDecomposition commit 1a37f6fe95badb1e5f99707a485503d213fd9d49 hanya acuan keluaran dan terminologi, tidak dieksekusi.'
 return s

def check(s):
 b=baseline()['buku'][str(s['number'])];assert s['title']==b['title'] and s['target']==b['target'] and s['original_bounds']==b['bounds'];assert s['metadata']['batas_cakupan']==b['bounds']
 assert 18<=len(s['chapters'])<=24;assert len({len(c['units']) for c in s['chapters']})>1
 ids=[];titles=[]
 for i,c in enumerate(s['chapters'],1):
  assert c['title'] and c['note'] and c['bounds'];assert 5<=len(c['units'])<=7
  for j,u in enumerate(c['units']):
   assert u['id']==f'B{s["number"]}-{i:02}{chr(65+j)}';ids.append(u['id']);titles.append(u['title']);assert u['role'] in ['fondasi','inti','uji'];assert u['note'].strip();assert list(u['brief'])==LABELS
   assert 3<=len(u['brief']['Poin bahasan'].split(';'))<=5
   for text in [u['title'],u['note'],*u['brief'].values()]:
    assert text.strip() and not re.search(r'\b(TODO|TBD|placeholder)\b',text,re.I)
 assert len(ids)==len(set(ids)) and len(titles)==len(set(titles))
 assert s['metadata']['hasil_belajar']==[[u['brief']['Tujuan'] for u in c['units']] for c in s['chapters']]
 return len(ids)
def check_all(ss):
 assert [s['number'] for s in ss]==list(BOOKS);assert len({len(s['chapters']) for s in ss})==2
 known={u['id'] for s in ss for c in s['chapters'] for u in c['units']}
 for s in ss:
  check(s)
  for c in s['chapters']:
   for u in c['units']:
    for text in u['brief'].values():
     for r in re.findall(r'B(?:23|24)-\d{2}[A-G]',text):assert r in known,(u['id'],r)
 check_graph(ss)
 return known
def render(s):
 check(s);e=lambda v:html.escape(v,quote=False)
 # Preserve original outer title and Catatan Batas verbatim.
 b=baseline()['buku'][str(s['number'])];prefix=b['skeleton'].rsplit('</details>',1)[0].rstrip()
 lines=[prefix,'','## Metadata Buku','']+[f'- **{k}:** '+e(json.dumps(v,ensure_ascii=False) if isinstance(v,list) else v) for k,v in s['metadata'].items()]+['','## Daftar Bab Buku '+str(s['number']),'']
 for i,c in enumerate(s['chapters'],1):
  lines+=['<details>',f'<summary><strong>Bab {i}: {e(c["title"])}</strong></summary>','','**Catatan:** '+e(c['note']),'','**Batas Bab:** '+e(c['bounds']),'']
  for j,u in enumerate(c['units']):
   lines+=['<details>',f'<summary><strong>{chr(65+j)}. {e(u["title"])}</strong></summary>','','**ID:** '+u['id'],'**Peran:** '+u['role'],'','**Catatan:** '+e(u['note']),'','**Brief:**']+[f'- **{k}:** {e(v)}' for k,v in u['brief'].items()]+['','</details>','']
  lines+=['</details>','']
 return '\n'.join(lines+['</details>',''])
def protected():
 for p,h in baseline()['protected'].items():assert sha(ROOT/p)==h,p
 assert len(baseline()['protected'])>0
 return len(baseline()['protected'])
def build():
 protected();ss=[fields(n) for n in BOOKS];check_all(ss)
 for s in ss:
  n=s['number'];dump(D/f'spec_buku_{n}.json',s);(ROOT/s['target']).write_text(render(s))
  # Export mirrors spec; deliberately no claim of an independent parser.
  dump(D/f'export_buku_{n}.json',s)
 validate()
def validate():
 ss=[fields(n) for n in BOOKS];check_all(ss)
 for s in ss:
  n=s['number'];assert json.loads((D/f'spec_buku_{n}.json').read_text())==s;assert json.loads((D/f'export_buku_{n}.json').read_text())==s;assert (ROOT/s['target']).read_text()==render(s)
  print(n,len(s['chapters']),check(s),sha(ROOT/s['target']))
 print('Protected',protected())
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);a=p.parse_args();(build if a.command=='build' else validate)()
