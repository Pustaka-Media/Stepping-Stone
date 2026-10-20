"""Taskcards Buku19–22. Target hanya ditulis melalui CLI blueprint_tools terisolasi.
Tidak mengubah atau memperluas guard pipeline R02 dan pipeline historis lain.
"""
import argparse,hashlib,html,json,re,subprocess,sys,unicodedata
from pathlib import Path
W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS'
LABELS=['Tujuan','Poin bahasan','Definisi & notasi','Rumus & prosedur','Contoh & latihan','Batas & asumsi','Keterkaitan']
BOOKS=(19,20,21,22)
CONTRACTS=[('B21-01E','Tujuan','σ∣K=id_K'),('B19-07C','Poin bahasan','N(r)≤N(w)/2<N(w)'),('B19-14C','Poin bahasan','D/(p)'),('B20-15C','Poin bahasan','Zorn'),('B20-16B','Poin bahasan','Ω′ algebraic atas citra'),('B21-05C','Poin bahasan','τ(y)−y'),('B21-15B','Poin bahasan','semuaσ∈Gal'),('B21-16A','Poin bahasan','Dedekind'),('B21-17D','Definisi & notasi','characteristic0'),('B22-16A','Poin bahasan','m∣n'),('B22-18C','Poin bahasan','Dedekind')]
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def baseline():return json.loads((D/'baseline_pembangunan_r04_19_22.json').read_text())
def protected():
 bs=baseline()
 for p,h in bs['protected'].items():assert sha(ROOT/p)==h,('outside scope modified',p)
 return len(bs['protected'])
def specs():
 ss=[]
 for n in BOOKS:
  bs=baseline()['books'][str(n)];cs=[]
  for ln,line in enumerate((D/f'cards_buku_{n}.txt').read_text().splitlines(),1):
   if not line.strip():continue
   a=[x.strip() for x in line.split('|')]
   if line.startswith('@ '):
    assert len(a)==4,(n,ln,len(a));title,note,definition,bounds=a
    cs.append({'title':title[2:],'note':note,'definition':definition,'bounds':bounds,'units':[]})
   else:
    assert len(a) in (3,4),(n,ln,len(a))
    if len(a)==4:title,goal,steps,example=a
    else:title,steps,example=a;goal=steps.split(';')[0]
    uid=f'B{n}-{len(cs):02}{chr(65+len(cs[-1]["units"]))}'
    c=cs[-1];points=[p.strip() for p in steps.split(';')]
    u={'id':uid,'title':title,'role':'uji' if any(w in title.lower() for w in ['kasus','gagal','batas','tandingan','dossier','audit','bukan','sintesis']) else 'fondasi' if len(c['units'])==0 else 'inti','source_line':ln,'note':'Titik penentu argumen: '+points[-1]+'.','brief':dict(zip(LABELS,['Pembaca mampu menyelesaikan tugas: '+goal+'.','; '.join('• '+p for p in points),c['definition'],'Urutan yang harus dijustifikasi: '+'. '.join(points)+'.',example,c['bounds'],'']))}
    u['note']+=f' ID {uid}; peran {u["role"]}.';c['units'].append(u)
  cs[0]['note']=bs['bounds']+' '+cs[0]['note']
  for c in cs:c['focus']=c['title'];c['outcomes']=[u['brief']['Tujuan'] for u in c['units']]
  ss.append({'number':n,'title':bs['title'],'target':bs['target'],'original_bounds':bs['bounds'],'metadata':{'fokus':bs['title'],'level':'S1 GLOBAL, pembuktian aljabar elementer dan konstruksi himpunan dengan Zorn dinyatakan pada Buku20.','posisi':f'Rumpun04 Buku{n}; melengkapi17–18 yang tidak ditulis ulang.','prasyarat':{19:'Buku17–18 domain,ideal,quotient; polynomial dan complex arithmetic Buku05/10.',20:'Buku19 PID polynomial,Bézout,irreducibility; linear algebra Buku09.',21:'Buku20 finite degree,embedding,splitting,normal,separable; grup/subgroup/solvable dan A5 simple Buku12–16.',22:'Buku20 splitting/degree,separable; Buku21 finite Galois dan Dedekind; finite abelian groups Buku16.'}[n],'konvensi':'Domain/field komutatif ber-1 nonnol; peta field unital. Degree finite dinyatakan lokal. Galois berarti finite normal separable pada theorem korespondensi. Radical iff hanya characteristic0.','jalur_inti':'Urutan Bab mengikuti dependensi; taskcards memuat langkah dan kasus tersendiri. ID Alat juga menandai urutan pedagogis, bukan klaim semua lemma sebelumnya perlu secara minimal.','pengayaan':'Konstruksi closure dan proof Artin/Kummer elementer dibatasi; tanpa infinite Galois topology,teori bilangan lanjut,kode atau kriptografi.','tujuan':[c['note'] for c in cs],'cakupan':[c['title'] for c in cs],'hasil_belajar':[c['outcomes'] for c in cs],'batas_cakupan':bs['bounds'],'pola_evaluasi':'Sertifikat proof,hitungan exact,counterexample,domain-codomain dan hypothesis tiap theorem.','rujukan':'sumber_pembangunan_r04_19_22.json: Judson lima file satu karya dibaca selektif; gap proof dilengkapi lokal pada penutupan_celah_bukti_r04_19_22.md, bukan triangulasi independen.'},'chapters':cs})
 units=[u for s in ss for c in s['chapters'] for u in c['units']]
 for i,u in enumerate(units):
  earlier=units[i-1]['id'] if i else None;later=units[i+1]['id'] if i+1<len(units) else None
  u['brief']['Keterkaitan']='; '.join(['Alat: '+(earlier or 'Buku17–18,ideal dan quotient serta bekal metadata buku'),'Pemakai: '+(later or 'tidak dinyatakan'),'Orientasi: '+(later or 'Buku23–27 dan34–38 sesuai pemilik topik'),'Catatan: urutan pedagogis; bekal tambahan dan batas rinci pada metadata buku serta Catatan Bab'])
 return ss

def check(ss):
 assert [s['number'] for s in ss]==list(BOOKS);assert len({len(s['chapters']) for s in ss})==4
 known={u['id']:u for s in ss for c in s['chapters'] for u in c['units']};edges=[]
 for s in ss:
  old=baseline()['books'][str(s['number'])];assert (s['title'],s['target'],s['original_bounds'])==(old['title'],old['target'],old['bounds']);assert s['metadata']['batas_cakupan']==old['bounds']
  assert 18<=len(s['chapters'])<=24;assert len({len(c['units']) for c in s['chapters']})>1
  assert old['bounds'] in s['chapters'][0]['note'];assert len({c['title'] for c in s['chapters']})==len(s['chapters'])
  titles=set();goals=set()
  for i,c in enumerate(s['chapters'],1):
   assert 5<=len(c['units'])<=7;assert all(c[k].strip() for k in ['title','note','bounds','definition']);assert c['outcomes']==[u['brief']['Tujuan'] for u in c['units']]
   for j,u in enumerate(c['units']):
    assert u['id']==f'B{s["number"]}-{i:02}{chr(65+j)}';assert list(u['brief'])==LABELS
    assert u['title'] not in titles;assert u['brief']['Tujuan'] not in goals;titles.add(u['title']);goals.add(u['brief']['Tujuan'])
    for v in [u['note'],*u['brief'].values()]:assert v.strip() and not re.search(r'\b(TODO|TBD|placeholder|v2)\b|\d{4}-\d{2}-\d{2}',v,re.I)
    points=u['brief']['Poin bahasan'].split(';');assert 3<=len(points)<=5,(u['id'],len(points))
    for p in points:
     p=p.strip().removeprefix('•').strip();words=[x for x in p.split() if any(ch.isalnum() for ch in x)]
     assert len(words)>=2 or any(unicodedata.category(ch).startswith('S') for ch in p),('short point',u['id'],p)
    m=re.fullmatch(r'Alat: (.+); Pemakai: (.+); Orientasi: (.+); Catatan: (.+)',u['brief']['Keterkaitan']);assert m
    for ref in re.findall(r'B\d{2}-\d{2}[A-G]',m[1]):assert ref in known and ref<u['id'] and u['id'] in known[ref]['brief']['Keterkaitan'].split(';')[1]
    for ref in re.findall(r'B\d{2}-\d{2}[A-G]',m[2]):assert ref in known and ref>u['id'] and u['id'] in known[ref]['brief']['Keterkaitan'].split(';')[0];edges.append([u['id'],ref])
 for uid,label,term in CONTRACTS:assert term in known[uid]['brief'][label],('scope anchor',uid,term)
 return {'briefs':len(known),'edges':edges,'missing_backlinks':0,'forward_tools':0}

def render(s):
 esc=lambda x:html.escape(x,quote=False);out=['# '+s['title'],'',f'## Daftar Bab Buku {s["number"]:02}','']
 for i,c in enumerate(s['chapters'],1):
  out+=['<details>',f'<summary><strong>Bab {i}: {esc(c["title"])}</strong></summary>','','**Catatan:** '+esc(c['note']),'']
  for j,u in enumerate(c['units']):out+=['<details>',f'<summary><strong>{chr(65+j)}. {esc(u["title"])}</strong></summary>','','**Catatan:** '+esc(u['note']),'','**Brief:**']+[f'- **{k}:** '+esc(v) for k,v in u['brief'].items()]+['','</details>','']
  out+=['</details>','']
 return '\n'.join(out)
def validate():
 protected();ss=specs();g=check(ss)
 for s in ss:
  assert (ROOT/s['target']).read_text()==render(s)
  for kind in ['spec','export']:assert json.loads((D/f'{kind}_buku_{s["number"]}.json').read_text())==s
 print('PASS',[(s['number'],len(s['chapters']),sum(len(c['units']) for c in s['chapters'])) for s in ss],protected());return ss,g

def build():
 protected();ss=specs();g=check(ss)
 for s in ss:
  p=D/f'spec_buku_{s["number"]}.json';dump(p,s)
  subprocess.run([sys.executable,'-m','blueprint_tools','run',str(p)],cwd=W/'pipeline_r04_lanjutan',check=True)
  dump(D/f'export_buku_{s["number"]}.json',s)
 dump(D/'graf_keterkaitan_r04_19_22.json',g);validate()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);a=p.parse_args();(build if a.command=='build' else validate)()
