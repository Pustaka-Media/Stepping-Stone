"""Pipeline Buku28 terpisah; metadata tidak dirender, mengikuti H1/H2 Pasal6–11.
Export tetap salinan spec; pemeriksaan target terpisah ada pada uji_buku_28.py.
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
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_06_ALJABAR_KHUSUS'
LABELS=['Tujuan','Poin bahasan','Definisi & notasi','Rumus & prosedur','Contoh & latihan','Batas & asumsi','Keterkaitan']
ID=r'B\d{2}-\d{2}[A-G]'
CONTRACTS=[('B28-02C','Batas & asumsi','Selalu tambah simbol baru'),('B28-02E','Definisi & notasi','S¹=S jika'),('B28-04E','Definisi & notasi','hingga dan cancellative kiri maupun kanan'),('B28-05B','Batas & asumsi','kosong'),('B28-09C','Batas & asumsi','f unital'),('B28-12E','Batas & asumsi','nonkosong'),('B28-16C','Batas & asumsi','H-class'),('B28-17B','Batas & asumsi','komutativitas')]
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def baseline():return json.loads((D/'baseline_pembangunan_buku_28.json').read_text())
def protected():
 bs=baseline()
 for p,h in bs['protected'].items():assert sha(ROOT/p)==h,('outside scope changed',p)
 return {'all_existing_files':len(bs['protected']),'production_files':len(bs['protected_blueprints']),'historical_tools':len(bs['protected_tools'])}
def check_points(text,uid):
 for raw in text.split(';'):
  point=raw.strip().removeprefix('•').strip()
  words=[w for w in point.split() if any(ch.isalnum() for ch in w)]
  assert len(words)>=2 or any(unicodedata.category(ch).startswith('S') for ch in point),('short point',uid,point)
 return True

def spec():
 bs=baseline();cs=[]
 for ln,line in enumerate((D/'field_brief_buku_28.txt').read_text().splitlines(),1):
  if not line.strip():continue
  a=[x.strip() for x in line.split('|')]
  if line.startswith('@ '):
   assert len(a)==3,(ln,len(a));cs.append({'title':a[0][2:],'note':a[1],'bounds':a[2],'units':[]})
  else:
   assert len(a)==10,(ln,len(a));title,role,goal,points,definition,procedure,example,bounds,links,note=a
   assert goal[0].islower();uid=f'B28-{len(cs):02}{chr(65+len(cs[-1]["units"]))}'
   cs[-1]['units'].append({'id':uid,'title':title,'role':role,'note':note,'source_line':ln,'source_links':links,'brief':dict(zip(LABELS,['Pembaca '+goal+'.','; '.join('• '+p.strip() for p in points.split(';')),definition,procedure,example,bounds,links]))})
 # Move original book Catatan to first Bab Catatan, no wrapper or metadata above H2.
 cs[0]['note']=bs['bounds']+' '+cs[0]['note']
 units={u['id']:u for c in cs for u in c['units']};incoming={uid:[] for uid in units};parsed={}
 for uid,u in units.items():
  refs=list(dict.fromkeys(re.findall(ID,u['source_links'])))
  assert all(ref in units and ref!=uid for ref in refs),(uid,refs)
  early=[ref for ref in refs if ref<uid];later=[ref for ref in refs if ref>uid];parsed[uid]=(early,later)
  for ref in early:incoming[ref].append(uid)
 for uid,u in units.items():
  early,later=parsed[uid]
  u['brief']['Keterkaitan']='; '.join(['Alat: '+(', '.join(early) if early else 'bekal himpunan/fungsi dan induksi elementer'),'Pemakai: '+(', '.join(incoming[uid]) if incoming[uid] else 'tidak dinyatakan'),'Orientasi: '+(', '.join(later) if later else 'tidak dinyatakan'),'Catatan: '+u['source_links']])
 for c in cs:
  c['focus']=c['title'];c['outcomes']=[u['brief']['Tujuan'] for u in c['units']]
 return {'number':28,'title':bs['title'],'target':bs['target'],'original_bounds':bs['bounds'],'metadata':{'fokus':'Struktur asosiatif satu operasi tanpa asumsi invers.','level':'S1 GLOBAL; contoh hingga dan konstruksi universal elementer.','posisi':'Aljabar, Rumpun06 Aljabar Khusus; Buku28 sebelum multilinear Buku29.','prasyarat':'Himpunan, fungsi, relasi ekuivalensi, produk kartesius dan induksi; Buku12–14 hanya pembanding grup, bukan sumber aksioma invers tersembunyi.','konvensi':'Semigrup nonkosong. Monoid boleh trivial. Homomorfisme monoid unital, submonoid memuat1 ambient. Ideal nonkosong. Komposisi fg=f∘g. S¹ mempertahankan satu lama bila ada, U(S) selalu menambah satu baru.','jalur_inti':'Bab1–14 membangun struktur/peta/quotient;15–17 memberi pendalaman hingga dan band;18 sintesis. Fondasi/inti/uji tersimpan per unit.','pengayaan':'Green L,R,J,H melalui ideal utama saja; D=J, theorem Green dan Rees matrix tidak diajarkan.','tujuan':[c['note'] for c in cs],'cakupan':[c['title'] for c in cs],'hasil_belajar':[c['outcomes'] for c in cs],'batas_cakupan':bs['bounds'],'pola_evaluasi':'Sertifikat aksioma, witness gagal, bebas wakil, diagram peta dan pemisah model untuk normal form.','rujukan':'sumber_pembangunan_buku_28.json membatasi pembacaan mathlib4 pada Con, quotient, kernel/lift dan free monoid; bukti elementer tambahan lokal, tanpa menjalankan Lean/GAP/Sage.'},'chapters':cs}

def check(s):
 bs=baseline();assert (s['number'],s['title'],s['target'],s['original_bounds'])==(28,bs['title'],bs['target'],bs['bounds'])
 assert s['metadata']['batas_cakupan']==bs['bounds'];assert 18<=len(s['chapters'])<=24
 assert len({len(c['units']) for c in s['chapters']})>1
 assert bs['bounds'] in s['chapters'][0]['note']
 units={u['id']:u for c in s['chapters'] for u in c['units']};edges=[];titles=set()
 for i,c in enumerate(s['chapters'],1):
  assert all(c[k].strip() for k in ['title','note','bounds','focus']);assert 5<=len(c['units'])<=7
  assert c['outcomes']==[u['brief']['Tujuan'] for u in c['units']]
  for j,u in enumerate(c['units']):
   assert u['id']==f'B28-{i:02}{chr(65+j)}';assert u['title'] not in titles;titles.add(u['title'])
   assert u['role'] in ['fondasi','inti','uji'];assert list(u['brief'])==LABELS
   for value in [u['title'],u['note'],*u['brief'].values()]:
    assert value.strip() and not re.search(r'\b(TODO|TBD|placeholder)\b',value,re.I)
    for ref in re.findall(ID,value):assert ref in units,(u['id'],ref)
   p=u['brief']['Poin bahasan'];assert 3<=len(p.split(';'))<=5;check_points(p,u['id'])
   m=re.fullmatch(r'Alat: (.+); Pemakai: (.+); Orientasi: (.+); Catatan: (.+)',u['brief']['Keterkaitan']);assert m
   for ref in re.findall(ID,m[1]):
    assert ref<u['id'],('forward tool',u['id'],ref)
    consumers=units[ref]['brief']['Keterkaitan'].split(';')[1]
    assert u['id'] in re.findall(ID,consumers),('missing consumer',u['id'],ref)
   for ref in re.findall(ID,m[2]):
    assert ref>u['id'];assert u['id'] in re.findall(ID,units[ref]['brief']['Keterkaitan'].split(';')[0]);edges.append([u['id'],ref])
 for uid,label,term in CONTRACTS:assert term in units[uid]['brief'][label],('scope anchor missing',uid,term)
 assert s['metadata']['hasil_belajar']==[c['outcomes'] for c in s['chapters']]
 return {'units':len(units),'consumer_edges':edges,'missing_backlinks':0,'forward_tools':0}

def render(s):
 e=lambda v:html.escape(v,quote=False)
 lines=['# '+s['title'],'','## Daftar Bab Buku 28','']
 for i,c in enumerate(s['chapters'],1):
  lines+=['<details>',f'<summary><strong>Bab {i}: {e(c["title"])}</strong></summary>','','**Catatan:** '+e(c['note']),'']
  for j,u in enumerate(c['units']):
   lines+=['<details>',f'<summary><strong>{chr(65+j)}. {e(u["title"])}</strong></summary>','','**Catatan:** '+e(u['note']+f' ID {u["id"]}; peran {u["role"]}.'),'','**Brief:**']
   lines += [f'- **{k}:** '+e(v) for k,v in u['brief'].items()]+['','</details>','']
  lines+=['</details>','']
 return '\n'.join(lines)

def validate():
 protected();s=spec();g=check(s)
 assert (ROOT/s['target']).read_text()==render(s)
 for name in ['spec_buku_28.json','export_buku_28.json']:assert json.loads((D/name).read_text())==s
 print('PASS validate Buku28',len(s['chapters']),g['units'],sha(ROOT/s['target']),protected())
 return s,g

def build():
 protected();s=spec();g=check(s)
 dump(D/'spec_buku_28.json',s);dump(D/'export_buku_28.json',s);dump(D/'graf_keterkaitan_buku_28.json',g)
 (ROOT/s['target']).write_text(render(s));validate()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);a=p.parse_args();(build if a.command=='build' else validate)()
