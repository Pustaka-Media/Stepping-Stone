"""Produksi terpisah Buku25–27 atas mandat eksplisit Operator tiga target.
Tidak mengubah pipeline/target23–24; export adalah salinan spec, bukan parser mandiri.
"""
import argparse
import hashlib
import html
import json
import re
import unicodedata
from pathlib import Path
W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_05_MODUL_KOMUTATIF_GEOMETRI_ALJABAR'
BOOKS=(25,26,27)
LABELS=['Tujuan','Poin bahasan','Definisi & notasi','Rumus & prosedur','Contoh & latihan','Batas & asumsi','Keterkaitan']
ID=r'B(?:23|24|25|26|27)-\d{2}[A-G]'
PREREQ={25:'B23-03A, B23-07C: modul dan quotient; Buku18 ideal/prime/quotient. B24-02D, B24-08A menyediakan ACC dan Noetherian bila existence digunakan.',26:'Buku23 modul, universal free property, kernel dan quotient; Buku25 localization sebagai bekal khusus. Pilihan preimage arbitrary memakai aksioma pilihan sebagai latar eksplisit B26-09C; tidak dianggap hasil tanpa prasyarat.',27:'Buku18 ring/ideal/quotient; B24-08A Hilbert/ACC, B25-04C universal localization; fungsi polynomial serta linear algebra Buku09. Nullstellensatz dibuktikan lokal B27-05A–07F, tidak memakai Chevalley.'}
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def baseline():return json.loads((D/'baseline_pembangunan_r05_25_27.json').read_text())
def external_units():
 return {u['id']:u for n in (23,24) for c in json.loads((D/f'spec_buku_{n}.json').read_text())['chapters'] for u in c['units']}
def specs():
 ss=[]
 for n in BOOKS:
  original=baseline()['buku'][str(n)];cs=[]
  for ln,line in enumerate((D/f'field_brief_buku_{n}.txt').read_text().splitlines(),1):
   if not line.strip():continue
   a=[s.strip() for s in line.split('|')]
   if line.startswith('@ '):
    assert len(a)==3,(n,ln);cs.append({'title':a[0][2:],'note':a[1],'bounds':a[2],'units':[]})
   else:
    assert len(a)==10,(n,ln,len(a));title,role,goal,points,definition,procedure,example,bounds,links,note=a
    assert goal[0].islower()
    cs[-1]['units'].append({'id':f'B{n}-{len(cs):02}{chr(65+len(cs[-1]["units"]))}','title':title,'role':role,'note':note,'source_line':ln,'source_links':links,'brief':dict(zip(LABELS,['Pembaca mampu '+goal+'.','; '.join('• '+v.strip() for v in points.split(';')),definition,procedure,example,bounds,links]))})
  ss.append({'number':n,'title':original['title'],'target':original['target'],'original_bounds':original['bounds'],'metadata':{'fokus':original['title'],'level':'S1 GLOBAL; aljabar homologis sebagai pengayaan S1 dengan resolusi konkret' if n==26 else 'S1 GLOBAL','posisi':f'Aljabar — Rumpun05, Buku{n}','prasyarat':PREREQ[n],'konvensi':'R komutatif ber-1; modul unital. Ring nol diizinkan, tetapi prima/maximal proper dan domain/field nonnol. Jika R=0 semua modul unital nol; konstruksi bebas/homologi mereduksi ke objek nol. Medan k dan characteristic disebut pada unit terkait.','jalur_inti':'Urutan Bab; setiap Brief tujuh label. Alat adalah bekal tersedia, Orientasi memuat rujukan maju/pembacaan lanjutan; bukan prasyarat diam-diam.','pengayaan':'Counterexample, map witness dan tugas verifikasi; tidak membuka scheme/sheaf, derived categories, spectral sequences atau kriptografi kurva.','tujuan':[c['note'] for c in cs],'cakupan':[c['title'] for c in cs],'hasil_belajar':[[u['brief']['Tujuan'] for u in c['units']] for c in cs],'batas_cakupan':original['bounds'],'pola_evaluasi':'Sebut ring/medan, domain-codomain, witness, kernel/image dan hypothesis; theorem umum tidak disahkan oleh fixture finite.','rujukan':'The Stacks Project, Commutative Algebra, commit a04446e57ec1fbc252a871afcec7752fb2807b14, algebra.tex: localization, spectrum, Ext/Tor dan Nullstellensatz dibaca selektif. Proof elementer dilengkapi lokal; arah Ext pertama memakai precomposition, bukan arah keliru pada snapshot lemma-ext-welldefined. Dokumentasi Macaulay2 hanya pembanding historis, tidak dijalankan. Ledger sumber pembangunan25–27 menjelaskan pembatasan.'},'chapters':cs})
 # Normalize declarations from authored source; no semantic goal/proof generation.
 local={u['id']:u for s in ss for c in s['chapters'] for u in c['units']}
 known={**external_units(),**local};parsed={};incoming={uid:[] for uid in local}
 for uid,u in local.items():
  earlier=[];later=[]
  for ref in re.findall(ID,u['source_links']):
   assert ref in known,('source link missing',uid,ref)
   bucket=earlier if ref<uid else later
   assert ref!=uid,('self dependency',uid)
   if ref not in bucket:bucket.append(ref)
  for ref in earlier:
   if ref in incoming:incoming[ref].append(uid)
  parsed[uid]=(earlier,later)
 for uid,u in local.items():
  earlier,later=parsed[uid]
  # Keep the non-ID prerequisites authored for each unit in an explicit final slot.
  context=re.sub(ID,'',u['source_links']).strip(' ;,.')
  u['brief']['Keterkaitan']='; '.join(['Alat: '+(', '.join(earlier) if earlier else 'bekal dasar yang disebut pada konteks'),'Pemakai: '+(', '.join(incoming[uid]) if incoming[uid] else 'tidak dinyatakan'),'Orientasi: '+(', '.join(later) if later else 'tidak dinyatakan'),'Catatan: '+u['source_links']])
 return ss

def check_points(text,uid):
 """Guard bentuk frasa, bukan penilaian kelengkapan makna atau proof."""
 for raw in text.split(';'):
  point=raw.strip().removeprefix('•').strip()
  words=[w for w in point.split() if any(ch.isalnum() for ch in w)]
  symbol=any(unicodedata.category(ch).startswith('S') for ch in point)
  assert len(words)>=2 or symbol,('butir kurang dua kata tanpa simbol',uid,point)
 return True

def check(ss):
 assert [s['number'] for s in ss]==list(BOOKS)
 local={u['id']:u for s in ss for c in s['chapters'] for u in c['units']};known={**external_units(),**local}
 edges=[]
 for s in ss:
  o=baseline()['buku'][str(s['number'])]
  assert (s['title'],s['target'],s['original_bounds'])==(o['title'],o['target'],o['bounds'])
  assert s['metadata']['batas_cakupan']==o['bounds'];assert 18<=len(s['chapters'])<=24
  assert len({len(c['units']) for c in s['chapters']})>1
  seen=set()
  for i,c in enumerate(s['chapters'],1):
   assert c['title'] and c['note'] and c['bounds'];assert 5<=len(c['units'])<=7
   for j,u in enumerate(c['units']):
    assert u['id']==f'B{s["number"]}-{i:02}{chr(65+j)}';assert u['title'] not in seen;seen.add(u['title'])
    assert u['role'] in ['fondasi','inti','uji'];assert u['note'];assert list(u['brief'])==LABELS
    assert 3<=len(u['brief']['Poin bahasan'].split(';'))<=5
    check_points(u['brief']['Poin bahasan'],u['id'])
    for v in [u['title'],u['note'],*u['brief'].values()]:
     assert isinstance(v,str) and v.strip();assert not re.search(r'\b(TODO|TBD|placeholder)\b',v,re.I)
     for ref in re.findall(ID,v):assert ref in known,(u['id'],ref)
    m=re.fullmatch(r'Alat: (.+); Pemakai: (.+); Orientasi: (.+); Catatan: (.+)',u['brief']['Keterkaitan']);assert m
    for ref in re.findall(ID,m[1]):assert ref<u['id'],('forward tool',u['id'],ref)
    for ref in re.findall(ID,m[2]):
     assert ref in local and ref>u['id'];target=local[ref]['brief']['Keterkaitan'].split(';')[0];assert u['id'] in re.findall(ID,target);edges.append([u['id'],ref])
  assert s['metadata']['hasil_belajar']==[[u['brief']['Tujuan'] for u in c['units']] for c in s['chapters']]
 assert len({len(s['chapters']) for s in ss})==3
 return {'units':len(local),'consumer_edges':edges,'backlinks_missing':0,'forward_tools':0}

def protected():
 bs=baseline()
 for category in ['protected','protected_tools']:
  for p,h in bs[category].items():assert sha(ROOT/p)==h,('outside scope changed',p)
 return len(bs['protected']),len(bs['protected_tools'])
def render(s):
 e=lambda v:html.escape(v,quote=False);o=baseline()['buku'][str(s['number'])]
 lines=[o['skeleton'].rsplit('</details>',1)[0].rstrip(),'','## Metadata Buku','']
 lines += [f'- **{k}:** '+e(json.dumps(v,ensure_ascii=False) if isinstance(v,list) else v) for k,v in s['metadata'].items()]
 lines+=['','## Daftar Bab Buku '+str(s['number']),'']
 for i,c in enumerate(s['chapters'],1):
  lines+=['<details>',f'<summary><strong>Bab {i}: {e(c["title"])}</strong></summary>','','**Catatan:** '+e(c['note']),'','**Fokus Bab:** '+e(c['title']),'**Capaian Bab:** '+e(' '.join(u['brief']['Tujuan'] for u in c['units'])),'**Batas Bab:** '+e(c['bounds']),'']
  for j,u in enumerate(c['units']):
   lines+=['<details>',f'<summary><strong>{chr(65+j)}. {e(u["title"])}</strong></summary>','','**ID:** '+u['id'],'**Peran:** '+u['role'],'','**Catatan:** '+e(u['note']),'','**Brief:**']+[f'- **{k}:** {e(v)}' for k,v in u['brief'].items()]+['','</details>','']
  lines+=['</details>','']
 return '\n'.join(lines+['</details>',''])
def build():
 protected();ss=specs();check(ss)
 for s in ss:
  dump(D/f'spec_buku_{s["number"]}.json',s);dump(D/f'export_buku_{s["number"]}.json',s);(ROOT/s['target']).write_text(render(s))
 validate()
def validate():
 ss=specs();g=check(ss)
 for s in ss:
  assert (ROOT/s['target']).read_text()==render(s)
  for kind in ['spec','export']:assert json.loads((D/f'{kind}_buku_{s["number"]}.json').read_text())==s
  print(s['number'],len(s['chapters']),sum(len(c['units']) for c in s['chapters']),sha(ROOT/s['target']))
 print('Protected',protected(),'graph edges',len(g['consumer_edges']))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);a=p.parse_args();(build if a.command=='build' else validate)()
