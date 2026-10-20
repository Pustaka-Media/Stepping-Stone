"""Pipeline baru, khusus29–33; tidak mengubah guard/tools historis."""
import argparse,hashlib,html,json,re,subprocess,sys,unicodedata
from pathlib import Path
W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_06_ALJABAR_KHUSUS'
BOOKS=(29,30,31,32,33)
LABELS=['Tujuan','Poin bahasan','Definisi & notasi','Rumus & prosedur','Contoh & latihan','Batas & asumsi','Keterkaitan']
# Shared chapter tools explicitly authored; within-Bab critical links below supplement them.
TOOLS={
29:['','','01A','03D','04B 02A','04D 05C','06B','05C 02A','08B','07A','10C','01C','10C 12B','13B 05C','14D 06B','14D 02A','08B','04B 15B 17C'],
30:['','01A 01B 01C','02C','03A 01C','01A','04A 05A','01C 05A','07B','04C','09A','02C 10A','11B 05A','02C 07A','05A 13A','14E','14A 15D B29-08B B29-13D','13A 14A 15A','01C 06A','06C 11B 17E'],
31:['','01A','02B','01A','04A B29-08B','03A','06D','02B','01B','05B 05E 09E','08A 10C 07B','11B','12E 08E','09C 11A 13C','08B 07B','03B B29-03B','16B 10C','14B 15B 17E','13B 11A','14C 19E'],
32:['','01B','01D 02E','03D','03A 02D','05A','03D','02D 07C','05D 08C 03D','03D 08C','02E 03D','11C','12E','12B','12E','03D','16C 07D','01B 03D','18C 03D','18C','09E 12E 20C'],
33:['','01C','02B 02C','03A','04D','04C','04D','07E','08A','09A 04D','03A','04E','12B','13A 11C','04E','15A 12A','16C 16D','02D 11A','18D','18D 04E','18D 04E','14C 14D 17D 21D']}
LOCAL={'B33-03E':['B32-02C'],'B33-12E':['B32-03A'],'B33-17E':['B32-12E'],'B29-05C':['B29-05B'],'B29-05E':['B29-05B'],'B29-14C':['B29-14B'],'B30-07B':['B30-07A'],'B30-13C':['B30-13A','B30-13B'],'B30-17E':['B30-17B','B30-17C'],'B31-06D':['B31-06B','B31-06C'],'B31-10C':['B31-10B'],'B31-13C':['B31-13A','B31-13B'],'B31-19B':['B31-19A'],'B32-11C':['B32-11A','B32-11B'],'B32-12A':['B32-11D','B32-11E'],'B33-17C':['B33-17A','B33-17B'],'B33-21B':['B33-21A']}
CONTRACTS=[('B29-03C','Poin bahasan','av⊗w=v⊗aw'),('B29-04C','Poin bahasan','j′jτ=τ'),('B29-08E','Poin bahasan','identity infinite rank'),('B29-12D','Poin bahasan','b(1,1)=1'),('B29-14C','Poin bahasan','independence'),('B30-01A','Definisi & notasi','[x,x]=0'),('B30-02B','Poin bahasan','dua belas'),('B30-13C','Poin bahasan','projection polynomial'),('B30-15D','Definisi & notasi','−φ∘ρ(x)'),('B30-17E','Poin bahasan','coefficients nonzero'),('B31-06A','Definisi & notasi','∣G∣ invertible'),('B31-08B','Poin bahasan','λ∈C'),('B31-10C','Poin bahasan','trace E=rank E'),('B31-13B','Poin bahasan','∏M_di(C)'),('B31-17B','Poin bahasan','balanced relation'),('B32-03A','Poin bahasan','b∧c'),('B32-09A','Poin bahasan','a△c≤'),('B32-11C','Poin bahasan','b∧s′≠0'),('B32-14B','Poin bahasan','tepat satu'),('B32-18C','Batas & asumsi','Tanpa delay'),('B33-10A','Poin bahasan','congruence compatibility'),('B33-16D','Poin bahasan','j=(j∧a)∨(j∧b)'),('B33-17C','Definisi & notasi','finite distributive'),('B33-21B','Poin bahasan','fμ∈P')]
NOTES={'B29-04C':'Komposisi harus bertipe benar: j′j pada T dan jj′ pada T′; uniqueness hanya untuk maps kompatibel dengan universal maps.','B29-12D':'Skew saja tidak memaksa diagonal nol ketika characteristic2; counterexample scalar product menutup kekeliruan itu.','B29-14C':'Spanning belum membuktikan basis; model subset menyuplai langkah independence yang tidak dieksekusi oleh dokumentasi Sage.','B30-02B':'Jacobi komutator dibuktikan oleh pembatalan words formal; tes matrices hanya ilustrasi.','B30-17E':'Projection polynomial h mengambil weight vector sebelum e/f menjangkau semua weights; characteristic0 menjamin coefficient tidak lenyap.','B31-06D':'Kernel projection invariant memberi complement setelah image dan restriction projection dibuktikan; ordinary complement saja tidak cukup.','B31-13C':'Class count dibandingkan dengan center commutant regular; completeness tidak diasumsikan ketika membangun daftar irreps.','B32-11C':'Jika join atom belum sama b,residual b∧s′ harus menghasilkan atom baru; finite hypothesis diperlukan.','B33-17C':'Join-prime finite mengubah join D menjadi downset D secara tepat; pada lattice nondistributive langkah ini gagal.','B33-21B':'Infimum prefixed elements perlu dibuktikan fixed dengan dua inequalities,tidak langsung disamakan dengan fixed point.'}
PREREQ={29:'Buku09–11 basis,dual,matrix,determinant; quotient vector spaces Buku23. Module tensor/Tor Buku26 hanya pembanding batas.',30:'Buku09–11 linear algebra,Buku17 associative algebra; tensor29 untuk operasi representasi. Tidak memerlukan Lie group.',31:'Buku12–16 finite groups,classes,cosets; Buku23 modules; Buku29 tensor/dual. Bagian character ordinary atas C.',32:'Set operations dan algebra elementary; order lattice yang dibutuhkan dibangun lokal sebelum equivalence. Kisi umum tetap33.',33:'Relations/posets elementer dan quotient equivalence; contoh subspaces Buku09. Boolean equivalence hanya dirujuk ke32.'}
SOURCE_MAP={29:{3:['R06-S03'],4:['R06-S03'],7:['R06-S03'],13:['R06-S04'],14:['R06-S04']},30:{1:['R06C-S12'],2:['R06-S05'],7:['R06C-S12'],14:['R06C-S12'],15:['R06C-S12'],16:['R06C-S12']},31:{3:['R06-S06'],6:['R06C-S10'],7:['R06C-S10'],9:['R06-S06','R06-S07','R06C-S11'],10:['R06C-S11'],11:['R06C-S11'],14:['R06-S07']},32:{1:['R06-S08'],2:['R06-S08'],3:['R06-S08'],4:['R06-S08'],11:['R06-S08'],12:['R06-S08']},33:{3:['R06-S08'],4:['R06-S08'],12:['R06-S08','R06-S09'],14:['R06-S09']}}
SOURCE_IDS={v for cs in SOURCE_MAP.values() for vs in cs.values() for v in vs}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def baseline():return json.loads((D/'baseline_pembangunan_r06_29_33.json').read_text())
def protected():
 for p,h in baseline()['protected'].items():assert sha(ROOT/p)==h,('protected changed',p)
 return len(baseline()['protected'])
def specs():
 ss=[]
 for n in BOOKS:
  bs=baseline()['books'][str(n)];cs=[]
  for ln,line in enumerate((D/f'cards_buku_{n}.txt').read_text().splitlines(),1):
   if not line.strip():continue
   a=[v.strip() for v in line.split(' | ')]
   if line.startswith('@ '):
    assert len(a)==4,(n,ln);title,note,definition,bounds=a;cs.append({'title':title[2:],'note':note,'definition':definition,'bounds':bounds,'units':[]})
   else:
    assert len(a) in (3,4),(n,ln,len(a))
    if len(a)==3:title,steps,example=a;goal=steps.split(';')[0]
    else:title,goal,steps,example=a
    points=[x.strip() for x in steps.split(';')];uid=f'B{n}-{len(cs):02}{chr(65+len(cs[-1]["units"]))}';c=cs[-1]
    brief=dict(zip(LABELS,['Pembaca mampu '+goal+'.','; '.join('• '+p for p in points),c['definition'],'Rangka argumen: '+'. '.join(points)+'.',example,c['bounds'],'']))
    u={'id':uid,'title':title,'source_line':ln,'note':NOTES.get(uid,'Langkah akhir yang perlu dipertanggungjawabkan: '+points[-1]+'.'),'brief':brief};c['units'].append(u)
  cs[0]['note']=bs['bounds']+' '+cs[0]['note']
  for i,c in enumerate(cs,1):
   c['focus']=c['title'];c['outcomes']=[u['brief']['Tujuan'] for u in c['units']]
   c['evidence']={'source_ids':SOURCE_MAP[n].get(i,[]),'local_proof':f'penutupan_celah_bukti_r06_29_33.md §{n-27}','scope':'Source IDs only selected definitions/statements/proofs per ledger read scope,not proof of every claim in Bab. Remaining arguments authored locally from preceding results and declared prerequisites.'}
  ss.append({'number':n,'title':bs['title'],'target':bs['target'],'original_bounds':bs['bounds'],'metadata':{'level':'S1 GLOBAL; proof dan constructive algebra; extensions dibatasi eksplisit.','fokus':bs['title'],'tujuan':[c['note'] for c in cs],'pengayaan':'Bagian pembanding symmetric/exterior,ekstensi sentral Lie,dan closure/order fixed points dibatasi lokal;tanpa teori lanjut yang dikecualikan batas asli.','posisi':f'Rumpun06 Buku{n}; Buku28 dipertahankan.','prasyarat':PREREQ[n],'konvensi':'k field. Tensor vector spaces finite-dimensional kecuali counterexample. Lie contoh char0; alternating wajib. Ordinary group characters atas C. Boolean asal nontrivial,quotient singleton diberi label. Lattice nonempty,set-sized.','cakupan':[c['title'] for c in cs],'hasil_belajar':[c['outcomes'] for c in cs],'batas_cakupan':bs['bounds'],'jalur_inti':'Urutan Bab dan Orientasi sebagai jalur baca. Alat adalah bekal Bab authored ditambah dependencies intraBab kritis; bukan klaim graf minimal/lengkap seluruh lemma.','pola_evaluasi':'Proof maps dan well-definedness; certificate exact/counterexample; sumber dan bukti lokal dibedakan.','rujukan':'sumber_pembangunan_r06_29_33.json; penutupan_celah_bukti_r06_29_33.md. Pembacaan selektif,bukan eksekusi software atau audit independen.','authoring':'Task,proof steps,contoh authored per unit. Definisi/Batas dibagi per Bab. Tujuan/kerangka prosedur/Catatan default diturunkan dari taskcard; bukan klaim prosa bebas seluruh unit.'},'chapters':cs})
 known={u['id']:u for s in ss for c in s['chapters'] for u in c['units']};refs={};order=list(known)
 for s in ss:
  assert len(TOOLS[s['number']])==len(s['chapters'])
  for i,c in enumerate(s['chapters']):
   rs=[r if r.startswith('B') else f'B{s["number"]}-{r}' for r in TOOLS[s['number']][i].split()]
   for u in c['units']:refs[u['id']]=sorted(set(rs+LOCAL.get(u['id'],[])))
 reverse={uid:[] for uid in known}
 for uid,rs in refs.items():
  for r in rs:assert r in known and r<uid,(uid,r);reverse[r].append(uid)
 for i,uid in enumerate(order):
  known[uid]['tools']=refs[uid];known[uid]['users']=reverse[uid]
  known[uid]['brief']['Keterkaitan']='; '.join(['Alat: '+(', '.join(refs[uid]) or 'bekal metadata buku'),'Pemakai: '+(', '.join(reverse[uid]) or 'tidak dicatat'),'Orientasi: '+(order[i+1] if i+1<len(order) else 'pemilik topik Buku34–38 sesuai batas'),'Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar'])
 return ss

def check(ss):
 assert [s['number'] for s in ss]==list(BOOKS);assert len({len(s['chapters']) for s in ss})==5
 known={u['id']:u for s in ss for c in s['chapters'] for u in c['units']};assert len(known)==sum(len(c['units']) for s in ss for c in s['chapters']);edges=[]
 for s in ss:
  old=baseline()['books'][str(s['number'])];assert (s['title'],s['target'],s['original_bounds'])==(old['title'],old['target'],old['bounds']);assert s['metadata']['batas_cakupan']==old['bounds'];assert old['bounds'] in s['chapters'][0]['note'];assert 18<=len(s['chapters'])<=24;assert len({len(c['units']) for c in s['chapters']})>1
  assert len({c['title'] for c in s['chapters']})==len(s['chapters'])
  assert all(s['metadata'][k] for k in ['fokus','level','posisi','prasyarat','jalur_inti','pengayaan','tujuan','cakupan','batas_cakupan','hasil_belajar','pola_evaluasi'])
  titles=set();goals=set()
  for i,c in enumerate(s['chapters'],1):
   assert set(c['evidence']['source_ids'])<=SOURCE_IDS;assert c['evidence']['local_proof']==f'penutupan_celah_bukti_r06_29_33.md §{s["number"]-27}'
   assert 5<=len(c['units'])<=7;assert all(c[k].strip() for k in ['title','note','definition','bounds']);assert c['outcomes']==[u['brief']['Tujuan'] for u in c['units']]
   for j,u in enumerate(c['units']):
    assert u['id']==f'B{s["number"]}-{i:02}{chr(65+j)}';assert list(u['brief'])==LABELS;assert u['title'] not in titles,('duplicate title',u['id']);titles.add(u['title']);assert u['brief']['Tujuan'] not in goals,('duplicate goal',u['id'],u['brief']['Tujuan']);goals.add(u['brief']['Tujuan'])
    for v in [u['note'],*u['brief'].values()]:assert v.strip() and not re.search(r'\b(TODO|TBD|placeholder|v2)\b|\d{4}-\d{2}-\d{2}',v,re.I)
    ps=u['brief']['Poin bahasan'].split(';');assert 3<=len(ps)<=5,(u['id'],'point count',len(ps))
    for p in ps:
     p=p.strip().removeprefix('•').strip();words=[v for v in p.split() if any(x.isalnum() for x in v)];assert len(words)>=2 or any(unicodedata.category(ch).startswith('S') for ch in p),('short point',u['id'],p)
    m=re.fullmatch(r'Alat: (.+); Pemakai: (.+); Orientasi: (.+); Catatan: (.+)',u['brief']['Keterkaitan']);assert m
    assert re.findall(r'B\d{2}-\d{2}[A-G]',m[1])==u['tools'];assert re.findall(r'B\d{2}-\d{2}[A-G]',m[2])==u['users']
    for ref in u['tools']:assert ref in known and ref<u['id'] and u['id'] in known[ref]['users'];edges.append([ref,u['id']])
    for ref in u['users']:assert ref in known and ref>u['id'] and u['id'] in known[ref]['tools']
 for uid,label,term in CONTRACTS:assert term in known[uid]['brief'][label],('critical anchor',uid,term)
 return {'briefs':len(known),'edges':edges,'missing_backlinks':0,'forward_tools':0,'role':'Bekal Bab authored dan dependencies intraBab kritis;bukan graf lengkap/minimal semua lemma.'}
def render(s):
 esc=lambda x:html.escape(x,quote=False);out=['# '+s['title'],'',f'## Daftar Bab Buku {s["number"]}','']
 for i,c in enumerate(s['chapters'],1):
  out+=['<details>',f'<summary><strong>Bab {i}: {esc(c["title"])}</strong></summary>','','**Catatan:** '+esc(c['note']),'']
  for j,u in enumerate(c['units']):out+=['<details>',f'<summary><strong>{chr(65+j)}. {esc(u["title"])}</strong></summary>','','**Catatan:** '+esc(u['note']),'','**Brief:**']+[f'- **{k}:** '+esc(v) for k,v in u['brief'].items()]+['','</details>','']
  out+=['</details>','']
 return '\n'.join(out)
def validate():
 protected();ss=specs();g=check(ss)
 ledger=json.loads((D/'sumber_pembangunan_r06_29_33.json').read_text());review=json.loads((D/'review_authoring_r06_29_33.json').read_text())
 assert (D/'penutupan_celah_bukti_r06_29_33.md').is_file()
 assert SOURCE_IDS<={r['id'] for r in ledger['sources']}
 assert ledger['target_hashes']==review['target_hashes']=={str(s['number']):sha(ROOT/s['target']) for s in ss}
 assert ledger['cards_hashes']=={str(n):sha(D/f'cards_buku_{n}.txt') for n in BOOKS}
 assert all(re.fullmatch('[0-9a-f]{40}',r['commit_sumber']) and re.fullmatch('[0-9a-f]{64}',r['sha256']) for r in ledger['sources'])
 for s in ss:
  assert (ROOT/s['target']).read_text()==render(s)
  for kind in ['spec','export']:assert json.loads((D/f'{kind}_buku_{s["number"]}.json').read_text())==s
 print('PASS',[(s['number'],len(s['chapters']),sum(len(c['units']) for c in s['chapters'])) for s in ss],protected());return ss,g

def build():
 protected();ss=specs();g=check(ss)
 for s in ss:
  p=D/f'spec_buku_{s["number"]}.json';dump(p,s);subprocess.run([sys.executable,'-m','blueprint_tools','run',str(p)],cwd=W/'pipeline_r06_lanjutan',check=True);dump(D/f'export_buku_{s["number"]}.json',s)
 dump(D/'graf_keterkaitan_r06_29_33.json',g);validate()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);a=p.parse_args();(build if a.command=='build' else validate)()
