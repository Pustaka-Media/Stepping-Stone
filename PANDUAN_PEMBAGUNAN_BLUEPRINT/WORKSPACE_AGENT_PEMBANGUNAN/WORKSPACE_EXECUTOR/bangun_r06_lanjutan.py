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
def canonical_exact(o):
 """Canonical JSON rational encoding, applied symmetrically to actual and expected."""
 if isinstance(o,dict):
  if set(o)=={'numerator','denominator'} and o['denominator']==1:return o['numerator']
  return {k:canonical_exact(v) for k,v in o.items()}
 if isinstance(o,list):return [canonical_exact(v) for v in o]
 return o

def dump(p,o):
 if p.name=='registry_contoh_r06_29_33.json':
  o=canonical_exact(o)
  o['encoding']='Exact rationals: denominator-one rationals and integers both JSON int; other rationals numerator/denominator. Same canonical encoder on actual and expected; no floating point. Dictionary keys stringified; exterior keys bitmasks.'
  assert all(c['actual']==c['expected'] for c in o['cases'])
 if p.name=='hasil_pembangunan_r06_29_33.json':
  o.update(phase='PERBAIKAN_R07_BUKU29_33',historical_snapshot='riwayat_artefak_r06_sebelum_r07.json',audit_status='BELUM_LULUS; status temuan diputuskan Auditor independen',repair_cards_hashes=repair_hashes(),generator_sha256=sha(Path(__file__)))
 p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')

def repair_hashes():
 return {p.name:sha(p) for p in sorted(D.glob('cards_r07_*.txt'))}

def prose(x):
 # Whitespace only: retain operators, coordinates, and the exact numerical anchor b(1,1).
 x=re.sub(r',(?=\S)',', ',x)
 for _,_,term in CONTRACTS:x=x.replace(re.sub(r',(?=\S)',', ',term),term)
 x=re.sub(r';(?=\S)','; ',x)
 verbs='Hitung|Evaluasi|Tetapkan|Uji|Expand|Ganti|Ambil|Daftar|Apply|Scan|Conjugate|Distribute|Map|Karena|Semua|menulis|memperoleh|menyimpulkan|mendapat|mendefinisikan|membuktikan|menunjukkan|menghitung|memakai|menetapkan|memberi|menghasilkan|conclude|menurunkan'
 x=re.sub(r'\b('+verbs+r')(?=[A-Z0-9(\[∣ΦΨμνρφΣ∧∨])',r'\1 ',x)
 return x

def capability(title,first):
 verbs={'Tahan':'memeriksa','Hitung':'menghitung','Evaluasi':'mengevaluasi','Pilih':'memilih','Tetapkan':'menetapkan','Ambil':'memilih','Uji':'menguji','Tulis':'menuliskan','Terapkan':'menerapkan','Substitusi':'mensubstitusikan','Gunakan':'menggunakan','Definisikan':'mendefinisikan','Pisahkan':'memisahkan','Susun':'menyusun','Enumerasi':'mengenumerasi','Bentuk':'membentuk','Perluas':'memperluas','Selesaikan':'menyelesaikan','Ganti':'mengganti','Bandingkan':'membandingkan','Faktorkan':'memfaktorkan','Periksa':'memeriksa','Pasangkan':'memasangkan','Pertukarkan':'mempertukarkan','Iterasikan':'mengiterasi','Mulai':'memulai','Kelompokkan':'mengelompokkan','Pecah':'memecah','Gabungkan':'menggabungkan','Nyatakan':'menyatakan','Simpan':'mencatat','Apply':'menerapkan','Compute':'menghitung','Expand':'mengembangkan','Evaluate':'mengevaluasi','Set':'menetapkan','Restrict':'membatasi','Multiply':'mengalikan','Replace':'mengganti','Check':'memeriksa','Distribute':'mendistribusikan','Differentiate':'mendiferensiasikan secara formal','Verify':'memverifikasi'}
 first=prose(first);head,sep,tail=first.partition(' ')
 if head in verbs:return 'Pembaca mampu '+verbs[head]+sep+tail+' dan memeriksa alasannya pada “'+title+'”.'
 return 'Pembaca mampu menjelaskan dasar dan konsekuensi langkah “'+first+'” pada “'+title+'”.'

def repair_data():
 ops={};examples={};deps={}
 for n in BOOKS:
  lines=[l for l in (D/f'cards_r07_operasional_{n}.txt').read_text().splitlines() if l.strip() and not l.startswith('#')]
  for l in lines:
   a=l.split(' :: ');assert len(a) in (2,3) and a[1].startswith('1) ') and ' 2) ' in a[1]
  ops[n]=[l.split(' :: ') for l in lines]
 for l in (D/'cards_r07_latihan_bab.txt').read_text().splitlines():
  if l.strip():key,value=l.split(' | ');examples[key]=value
 for l in (D/'cards_r07_dependensi.txt').read_text().splitlines():
  if not l.strip() or l.startswith('#'):continue
  key,*parts=l.split(' | ');deps[key]=parts
 cross=[]
 for l in (D/'cards_r07_pemakai_lintas_bab.txt').read_text().splitlines():
  if l.strip():
   target,source,reason=l.split(' | ');cross.append((target,source,reason))
 return ops,examples,deps,cross

def local_bounds(n,ch,letter,op):
 if len(op)==3:return op[2]
 if n==29:return 'k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.'
 if n==30:
  if ch==3 and letter=='C':return 'L finite-dimensional agar iterasi subspace stabil; k=Q atau C untuk contoh.'
  if ch==13 and letter=='E':return 'k=F2 untuk counterexample; tidak menggunakan division2 atau distinct-weight projections.'
  return 'k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew.'
 if n==31:
  if ch==5:return {'A':'G finite; V,W finite-dimensional atas C; aksi g pada tensor adalah product operator.', 'B':'G finite; V,W complex finite-dimensional; Hom action memerlukan inverse ρ(g⁻¹).', 'C':'G finite; V finite-dimensional untuk tensor-Hom onto; W complex finite-dimensional; aksi dual grup menggunakan inverse.', 'D':'G=S3; V=W=sign complex satu dimension; fixed berarti pointwise fixed, bukan sekadar invariant.', 'E':'G finite; atas C bilangan ∣G∣ invertible; averaging finite sum, bukan group integration.'}[letter]
  if (ch,letter) in [(3,'D'),(6,'E'),(20,'D')]:return 'G=C2, k=F2, dim V=2; characteristic membagi order grup dan Maschke tidak diterapkan.'
  if (ch,letter)==(8,'D'):return 'k=R, G=C3; scalar conclusion Schur atas C tidak diasumsikan.'
  return 'G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.'
 if n==32:
  if (ch,letter)==(10,'E'):return 'B=P(N) infinite; filter cofinite hanya closed finite meets; tidak memakai ultrafilter lemma infinite.'
  if ch==11:return 'B finite nontrivial; finite joins atom dan minimal nonzero element tersedia; tidak memakai ultrafilter lemma infinite.'
  if ch in (10,12,13,14,15,21):return 'B finite nontrivial untuk classification; sets pada powerset examples finite; semua hom unital.'
  if ch in (18,19,20):return 'Inputs two-valued dan circuits ideal combinational; Tanpa delay, hazards, atau klaim optimality fisik.'
  if ch in (16,17):return 'Ring Boolean unital; multiplication associative, x²=x; zero ring hanya sebagai quotient degenerat yang ditandai.'
  if ch==9:return 'I ideal Boolean; I=B menghasilkan quotient singleton yang diizinkan sebagai degenerasi, B asal nontrivial.'
  return 'B bounded distributive complemented, nontrivial; contoh yang menolak salah satu aksioma diberi nama model terpisah.'
 if ch==14:return 'Models finite terlabel; M3 three incomparable atoms, N5 pentagon chain; tidak mengklaim forbidden-sublattice theorem.'
 if ch==16:return {'A':'L bounded, j≠0 join-prime; distributivity tidak diperlukan untuk implication ke irreducible.', 'B':'L finite bounded, j≠0; semua proper lowers berhingga untuk unique-cover criterion.', 'C':'L finite bounded; x=0 empty join; induksi finite lower interval, tanpa perlu distributivity.', 'D':'L finite distributive; j join-irreducible nonzero; distributivity wajib untuk prime implication.', 'E':'M3 finite nondistributive dengan three distinct atoms; tidak menggunakan prime lemma distributive.'}[letter]
 if ch==17:return 'L finite distributive; J=J(L), D downset dalam J; finite join-primality wajib untuk preservation join dan surjectivity.'
 if ch==18:return {'A':'L finite nonempty lattice; bottom/top dibangun dengan iterated finite bounds.', 'B':'L=P(X), X arbitrary set; families boleh empty; universe untuk empty intersection tetap X.', 'C':'L=Q∩[0,1] infinite bounded lattice; density Q dan irrationality√2 sebagai bekal; completeness tidak diasumsikan.', 'D':'L set-sized order dengan supremum setiap subset termasuk empty; infimum diturunkan, bukan diasumsikan.', 'E':'L=Z usual order; binary min/max exist, tetapi tidak ada upper bound Z.'}[letter]
 if ch==19:return 'L set-sized complete lattice; c monotone, extensive, idempotent; closed joins dihitung dengan closure ordinary join.'
 if ch==21:return 'L set-sized complete lattice dan f monotone; tidak memakai continuity, contraction, atau transfinite iteration.'
 if ch==20:return 'f:P→Q dan g:Q→P monotone dengan f(x)≤y iff x≤g(y); bounds yang digunakan harus exist.'
 return 'L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.'

def baseline():return json.loads((D/'baseline_pembangunan_r06_29_33.json').read_text())
def protected():
 for p,h in baseline()['protected'].items():assert sha(ROOT/p)==h,('protected changed',p)
 return len(baseline()['protected'])
def specs():
 ss=[];ops,examples,intra,cross=repair_data()
 for n in BOOKS:
  bs=baseline()['books'][str(n)];cs=[];op_index=0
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
    op=ops[n][op_index];op_index+=1;first=op[1].split(' 2) ')[0][3:].rstrip('.')
    goal=capability(title,first)
    goals={'B29-01A':'Pembaca mampu memeriksa linearitas tiap slot melalui dua residual dan membedakannya dari linearitas pada direct product.',
     'B31-20E':'Pembaca mampu membedakan persamaan aksi grup dan Lie, serta menjelaskan mengapa class functions dan averaging finite G mengendalikan dekomposisi di buku ini.',
     'B32-21E':'Pembaca mampu menjelaskan equivalence struktur Boolean dan bounded distributive complemented lattice, serta memisahkannya dari normal forms logika dan model switching ideal.',
     'B33-12E':'Pembaca mampu membuktikan bahwa dua complements suatu elemen pada lattice bounded distributive harus sama, tanpa mengasumsikan existence complement bagi setiap elemen.',
     'B33-17B':'Pembaca mampu membuktikan bahwa Φ(x)={j∈J(L):j≤x} menjaga meet sebagai intersection dan join sebagai union dengan lemma join-prime.',
     'B33-22E':'Pembaca mampu membedakan lattice order dengan lattice aditif diskret, serta menempatkan Galois connection sebagai adjunction order.'}
    goal=goals.get(uid,goal)
    if uid=='B30-16C':goal='Pembaca mampu menurunkan x·T=σxT−Tρx dari aksi dual-tensor Lie dan membuktikan identifikasinya equivariant.'
    if uid=='B31-05C':goal='Pembaca mampu membuktikan bahwa Φ:V*⊗W→Hom(V,W) mengintertwine aksi grup g·T=σgTρ(g⁻¹).'
    definition='Notasi lokal: '+op[0]+'.'
    if uid=='B30-01A':definition+=' Bracket alternating: [x,x]=0.'
    if uid=='B31-06A':definition+=' ∣G∣ invertible dalam k.'
    if uid=='B33-17C':definition+=' L finite distributive.'
    brief=dict(zip(LABELS,[goal,'; '.join('• '+p for p in points),definition,op[1],example,local_bounds(n,len(cs),uid[-1],op),'']))
    brief={k:prose(v) for k,v in brief.items()}
    u={'id':uid,'title':title,'source_line':ln,'operational_line':op_index,'note':prose(NOTES.get(uid,c['note'])),'brief':brief};c['units'].append(u)
  assert op_index==len(ops[n]),(n,op_index,len(ops[n]))
  cs[0]['note']=bs['bounds']+' '+cs[0]['note']
  for i,c in enumerate(cs,1):
   key=f'B{n}-{i:02}';assert len(intra[key])==len(c['units'])
   # A substantive chapter calculation supplements up to three genuinely short examples.
   short=[u for u in c['units'] if len(u['brief']['Contoh & latihan'].split())<=6][:3]
   for u in short:u['brief']['Contoh & latihan']+=' '+prose(examples[key])
   pivot=c['units'][-2]['brief']['Rumus & prosedur'].split(' 2) ')[-1]
   c['critical_note']=prose('Titik verifikasi Bab: '+pivot).replace(';',' /')
   c['definition']=prose(c['definition']);c['bounds']=prose(c['bounds'])
   c['note']+=' Definisi Bab: '+c['definition']+' Batas Bab: '+c['bounds']
   c['focus']=c['title'];c['outcomes']=[u['brief']['Tujuan'] for u in c['units']]
   c['evidence']={'source_ids':SOURCE_MAP[n].get(i,[]),'local_proof':f'penutupan_celah_bukti_r06_29_33.md §{n-27}','scope':'Source IDs only selected definitions/statements/proofs per ledger read scope,not proof of every claim in Bab. Remaining arguments authored locally from preceding results and declared prerequisites.'}
  ss.append({'number':n,'title':bs['title'],'target':bs['target'],'original_bounds':bs['bounds'],'metadata':{'level':'S1 GLOBAL; proof dan constructive algebra; extensions dibatasi eksplisit.','fokus':bs['title'],'tujuan':[c['note'] for c in cs],'pengayaan':'Bagian pembanding symmetric/exterior,ekstensi sentral Lie,dan closure/order fixed points dibatasi lokal;tanpa teori lanjut yang dikecualikan batas asli.','posisi':f'Rumpun06 Buku{n}; Buku28 dipertahankan.','prasyarat':PREREQ[n],'konvensi':'k field. Tensor vector spaces finite-dimensional kecuali counterexample. Lie contoh char0; alternating wajib. Ordinary group characters atas C. Boolean asal nontrivial,quotient singleton diberi label. Lattice nonempty,set-sized.','cakupan':[c['title'] for c in cs],'hasil_belajar':[c['outcomes'] for c in cs],'batas_cakupan':bs['bounds'],'jalur_inti':'Urutan Bab sebagai jalur baca; Orientasi menunjuk pemeriksaan Bab, bukan unit berikutnya. Alat memuat bekal lintasBab dan dependensi intraBab dari kartu R07; belum audit theorem-dependency independen.','pola_evaluasi':'Proof maps dan well-definedness; certificate exact/counterexample; sumber dan bukti lokal dibedakan.','rujukan':'sumber_pembangunan_r06_29_33.json; penutupan_celah_bukti_r06_29_33.md. Pembacaan selektif,bukan eksekusi software atau audit independen.','authoring':'Poin historis dipertahankan; notasi dan dua langkah operasional per unit dari cards_r07_operasional. Definisi/Batas Bab dipisahkan dari hipotesis lokal; tujuan dibangkitkan dari tugas operasional, bukan Poin pertama. Catatan memakai peringatan Bab atau catatan kritis terpilih; latihan Bab melengkapi maksimal tiga contoh pendek per Bab.'},'chapters':cs})
 known={u['id']:u for s in ss for c in s['chapters'] for u in c['units']};refs={};order=list(known)
 for s in ss:
  assert len(TOOLS[s['number']])==len(s['chapters'])
  for i,c in enumerate(s['chapters']):
   rs=[r if r.startswith('B') else f'B{s["number"]}-{r}' for r in TOOLS[s['number']][i].split()]
   for j,u in enumerate(c['units']):
    local=[f'B{s["number"]}-{i+1:02}'+letter for letter in intra[f'B{s["number"]}-{i+1:02}'][j].split() if letter!='-']
    refs[u['id']]=sorted(set(rs+LOCAL.get(u['id'],[])+local))
    u['orientation']=('Pemeriksaan Bab pada '+c['units'][-1]['id']) if j+1<len(c['units']) else 'Integrasi hasil dan batas Bab: '+prose(c['title'])
    u['link_note']=c['critical_note']
 for target,source,reason in cross:
  assert target in known and source in known and source<target,(target,source)
  refs[target]=sorted(set(refs[target]+[source]))
  known[target].setdefault('cross_dependency_reasons',{})[source]=reason
 reverse={uid:[] for uid in known}
 for uid,rs in refs.items():
  for r in rs:assert r in known and r<uid,(uid,r);reverse[r].append(uid)
 for i,uid in enumerate(order):
  known[uid]['tools']=refs[uid];known[uid]['users']=reverse[uid]
  known[uid]['brief']['Keterkaitan']='; '.join(['Alat: '+(', '.join(refs[uid]) or 'bekal metadata buku'),'Pemakai: '+(', '.join(reverse[uid]) or 'tidak dicatat'),'Orientasi: '+known[uid]['orientation'],'Catatan: '+known[uid]['link_note']])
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
 esc=lambda x:x.replace('&','&amp;');out=['# '+s['title'],'',f'## Daftar Bab Buku {s["number"]}','']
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
 assert ledger['generator_sha256']==review['generator_sha256']==sha(Path(__file__))
 assert ledger['repair_cards_hashes']==review['repair_cards_hashes']==repair_hashes()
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
 dump(D/'graf_keterkaitan_r06_29_33.json',g)
 hashes={str(s['number']):sha(ROOT/s['target']) for s in ss}
 for name in ['sumber_pembangunan_r06_29_33.json','review_authoring_r06_29_33.json']:
  p=D/name;o=json.loads(p.read_text());o.update(target_hashes=hashes,repair_cards_hashes=repair_hashes(),repair_phase='R07_EXECUTOR_BELUM_AUDIT',generator_sha256=sha(Path(__file__)),historical_snapshot='riwayat_artefak_r06_sebelum_r07.json')
  if name.startswith('review_'):
   o['chapter_index']=[{'book':s['number'],'chapter':i,'title':c['title'],'bounds':c['bounds'],'units':[u['id'] for u in c['units']],'evidence':c['evidence']} for s in ss for i,c in enumerate(s['chapters'],1)]
   o['status']='BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R07'
   o['style_limits']=['Tujuan berasal dari tugas operasional, dengan tujuan khusus domain Lie/grup dan batas pemilik materi; masih perlu review prosa manusia.', 'Dua langkah per unit authored pada kartu R07, bukan concatenation Poin; belum seluruh bukti diverifikasi independen.', 'Definisi/Batas Bab berada di Catatan Bab; notasi dan hipotesis unit lokal. Beberapa hipotesis tetap bersama bila relevan.', 'Catatan unit memakai peringatan Bab atau catatan kritis terpilih, bukan 505 jebakan unik.', 'Latihan pengikat Bab ditambahkan ke maksimal tiga contoh pendek; ada penggunaan ulang calculation Bab pada beberapa unit.', 'Bekal dan dependensi authored reciprocal, bukan klaim graf minimal atau proof-dependency lengkap; perlu audit kebutuhan tiap edge.', 'Overlap belum exhaustive pairwise seluruh seri; sumber historis tetap pembacaan selektif, tanpa eksekusi Sage/GAP/Lean.']
   o['repair_review']={'chapters':100,'operational_units':505,'mathematical_status':'Authored repairs, not independent proof review; audit findings remain open pending Auditor.', 'style_limits':'Goals derived from operational tasks; chapter warnings reused across units; source support unchanged and selective.'}
  dump(p,o)
 validate()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);a=p.parse_args();(build if a.command=='build' else validate)()
