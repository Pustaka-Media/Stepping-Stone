"""Struktur/graf, fixture exact subset dan regresi mutant. Bukan audit matematika."""
from copy import deepcopy
from html.parser import HTMLParser
from itertools import product
from math import gcd
import html
import re
import bangun_r05_25_27 as b
class Nesting(HTMLParser):
 def __init__(self):super().__init__();self.depth=0;self.details=0;self.summaries=0
 def handle_starttag(self,tag,attrs):
  if tag=='details':self.depth+=1;self.details+=1;assert 1<=self.depth<=3
  if tag=='summary':self.summaries+=1;assert 1<=self.depth<=3
 def handle_endtag(self,tag):
  if tag=='details':assert self.depth>0;self.depth-=1

def inspect(text,s):
 p=Nesting();p.feed(text);assert p.depth==0
 units=[u for c in s['chapters'] for u in c['units']]
 assert p.details==1+len(s['chapters'])+len(units) and p.summaries==p.details
 blocks=text.split('**Brief:**\n')[1:];assert len(blocks)==len(units)
 for block,u in zip(blocks,units):
  parsed={}
  for line in block.split('</details>',1)[0].strip().splitlines():
   m=re.fullmatch(r'- \*\*(.*?):\*\* (.+)',line);assert m and m[1] not in parsed;parsed[m[1]]=html.unescape(m[2])
  assert list(parsed)==b.LABELS and parsed==u['brief']
 original=b.baseline()['buku'][str(s['number'])]['skeleton'].rsplit('</details>',1)[0].rstrip();assert text.startswith(original)
 return len(units)

def polynomial_add(*polys):
 out={}
 for p in polys:
  for exp,c in p.items():out[exp]=out.get(exp,0)+c
 return {e:c for e,c in out.items() if c}
def polynomial_mul(a,c):
 out={}
 for e,x in a.items():
  for f,y in c.items():
   g=tuple(i+j for i,j in zip(e,f));out[g]=out.get(g,0)+x*y
 return {e:c for e,c in out.items() if c}

def critical_guards(specs):
 units={u['id']:u for s in specs for c in s['chapters'] for u in c['units']}
 assert 'Noetherian' in units['B25-17A']['brief']['Batas & asumsi']
 assert 'Noetherian' in specs[0]['chapters'][12]['bounds']
 assert 'B24-02D' in units['B27-06A']['brief']['Keterkaitan']
 assert "Ext^i(M',N)→Ext^i(M,N)" in units['B26-13D']['brief']['Tujuan']
 assert 'algebraically closed' in units['B27-07D']['brief']['Batas & asumsi']
 assert 'n finite' in units['B27-07D']['brief']['Batas & asumsi']
 assert 'pilihan' in units['B26-09C']['brief']['Batas & asumsi']
 return True

def run():
 b.validate();ss=b.specs();graph=b.check(ss);critical_guards(ss);fixtures=[]
 def exact(uid,actual,expected,scope):
  assert actual==expected,(uid,actual,expected);fixtures.append({'id':uid,'actual':actual,'expected':expected,'scope':scope})
 for s in ss:inspect((b.ROOT/s['target']).read_text(),s)
 # All18 pairs of the finite localization Z6 at S={1,2,4}.
 S=[1,2,4];pairs=list(product(range(6),S))
 def equal(a,c):return any(u*(a[0]*c[1]-c[0]*a[1])%6==0 for u in S)
 def residue(a):return a[0]*pow(a[1]%3,-1,3)%3
 exact('B25-02A-complete-relation',all(equal(a,c)==(residue(a)==residue(c)) for a,c in product(pairs,repeat=2)),True,'All324 pairs, finite example only')
 exact('B25-02C-complete-transitivity',all(not(equal(a,c) and equal(c,d)) or equal(a,d) for a,c,d in product(pairs,repeat=3)),True,'All5832 triples; not proof for arbitrary R')
 exact('B25-04D-kernel',[a for a in range(6) if equal((a,1),(0,1))],[0,3],'Entire6 elements of Z6')
 exact('B25-05A-number-of-classes',sorted({residue(a) for a in pairs}),[0,1,2],'Complete finite model')
 exact('B25-05A-ring-operations',all(residue(((a[0]*c[1]+c[0]*a[1])%6,a[1]*c[1]%6))==(residue(a)+residue(c))%3 and residue((a[0]*c[0]%6,a[1]*c[1]%6))==residue(a)*residue(c)%3 for a,c in product(pairs,repeat=2)),True,'324 sums/products finite model')
 exact('B25-15A-opens',[[p for p in (2,3) if f%p!=0] for f in (0,1,2,3)], [[],[2,3],[3],[2]],'Prime names on Spec Z6; classification supplied mathematically')
 exact('B25-09C-residue',15*pow(2,-1,5)%5,0,'One residue example; nonzero in Z_(5) comes from domain proof')
 exact('B25-03F-nilpotent-denominator',[pow(2,n,4) for n in range(3)],[1,2,0],'S powers2 in Z4 contains0')
 for m,n in product(range(1,9),repeat=2):
  kernel=[a for a in range(n) if m*a%n==0];image={m*a%n for a in range(n)}
  exact(f'B26-12C-kernel-{m}-{n}',len(kernel),gcd(m,n),'64 finite cyclic pairs; general divisibility proof remains in Brief')
  exact(f'B26-14B-cokernel-{m}-{n}',n//len(image),gcd(m,n),'Quotient size, not equality with kernel as set')
 exact('B26-19A-model',[[a for a in range(4) if 6*a%4==0],sorted({6*a%4 for a in range(4)})],[[0,2],[0,2]],'Kernel/image both size2; quotient cosets separate')
 def dualmul(a,c):return(a[0]*c[0]%5,(a[0]*c[1]+a[1]*c[0])%5)
 values=list(product(range(5),repeat=2));eps=(0,1)
 exact('B26-09E-periodic-kernel',[list(a) for a in values if dualmul(eps,a)==(0,0)],[[0,i] for i in range(5)],'All25 dual numbers over F5')
 exact('B26-09E-periodic-image',sorted([list(a) for a in {dualmul(eps,a) for a in values}]),[[0,i] for i in range(5)],'Complete finite dual-number example, not all fields proof')
 exact('B26-05D-tensor-map',[2*a%2 for a in range(2)],[0,0],'Tensor ×2 over Z with Z2')
 exact('B26-13D-chain-lift-type',[4*1,2*2],[4,4],'For f:Z2→Z4,[1]↦[2], alpha0=×2,alpha1=×1; precomposition reverses Ext first')
 exact('B26-16E-connecting',2//2%2,1,'Lift1, differential×2, inverse of inclusion×2 on its image')
 # Exact polynomial identity used by Rabinowitsch on J=(x²),f=x: 1=(1+tx)(1−tx)+t²x².
 one={(0,0):1};tx={(1,1):1};minus_tx={(1,1):-1};t2x2={(2,2):1}
 cert=polynomial_add(polynomial_mul(polynomial_add(one,tx),polynomial_add(one,minus_tx)),t2x2)
 exact('B27-07C-certificate',[[list(e),c] for e,c in cert.items()],[[[0,0],1]],'Universal symbolic identity over Z[x,t], hence fields via coefficient map')
 exact('B27-14A-substitution',[[list(e),c] for e,c in polynomial_add({(4,):1},{(4,):1}).items()],[[[4],2]],'Symbolic x²y+y² on parabola; characteristic2 coefficient maps to0')
 exact('B27-15C-parity',sorted(set(range(0,14,2))&set(range(3,14,2))),[],'Exponent grid illustration; all-degree parity proof in Brief')
 exact('B27-16C-parabola-origin-rank',int(any(v!=0 for v in [-2*0,1])),1,'Explicit gradient (0,1), rank from nonzero second entry')
 exact('B27-16D-cusp-origin-gradient',[-3*0**2,2*0],[0,0],'Characteristic0 sample')
 exact('B27-03E-F2',[((a*a)-a)%2 for a in range(2)],[0,0],'All2 elements; polynomial x²−x formally nonzero')
 mutants=[]
 def reject(name,mutate,checker=b.check):
  z=deepcopy(ss);mutate(z)
  try:checker(z)
  except (AssertionError,KeyError,TypeError,IndexError):mutants.append(name)
  else:raise AssertionError('Mutant accepted: '+name)
 reject('label_hilang',lambda z:z[0]['chapters'][0]['units'][0]['brief'].pop('Tujuan'))
 reject('catatan_kosong',lambda z:z[0]['chapters'][0]['units'][0].update(note=''))
 reject('batas_asli_berubah',lambda z:z[0].update(original_bounds='salah'))
 reject('poin_kurang',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Poin bahasan':'satu'}))
 reject('id_salah',lambda z:z[0]['chapters'][0]['units'][0].update(id='B25-99A'))
 reject('link_tidak_ada',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Keterkaitan':'Alat: B25-99A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: dasar'}))
 reject('alat_maju',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Keterkaitan':'Alat: B25-02A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: dasar'}))
 reject('klaim_pemakai_tanpa_balik',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Keterkaitan':'Alat: bekal dasar; Pemakai: B27-20E; Orientasi: tidak dinyatakan; Catatan: dasar'}))
 reject('format_nonbaku',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Keterkaitan':z[0]['chapters'][0]['units'][0]['brief']['Keterkaitan'].replace('Alat:','Alatnya:')}))
 reject('scope_local_global_dihapus',lambda z:z[0]['chapters'][16]['units'][0]['brief'].update({'Batas & asumsi':'R arbitrary tanpa hipotesis existence'}),critical_guards)
 reject('scope_existence_dihapus',lambda z:z[0]['chapters'][12].update(bounds='R arbitrary'),critical_guards)
 reject('arah_ext_dibalik',lambda z:z[1]['chapters'][12]['units'][3]['brief'].update({'Tujuan':'Ext^i(M,N)→Ext^i(Mprime,N) searah f'}),critical_guards)
 reject('closure_field_dihapus',lambda z:z[2]['chapters'][6]['units'][3]['brief'].update({'Batas & asumsi':'k arbitrary,n finite'}),critical_guards)
 reject('pilihan_basis_disembunyikan',lambda z:z[1]['chapters'][8]['units'][2]['brief'].update({'Batas & asumsi':'Lift arbitrary dianggap tanpa latar tambahan'}),critical_guards)
 text=b.render(ss[0])
 for name,bad in [('nesting_hilang',text.replace('</details>','',1)),('label_target_rusak',text.replace('- **Tujuan:**','- **Salah:**',1))]:
  try:inspect(bad,ss[0])
  except AssertionError:mutants.append(name)
  else:raise AssertionError(name)
 paths=[b.ROOT/s['target'] for s in ss]+[b.D/f'{kind}_buku_{n}.json' for n in b.BOOKS for kind in ['spec','export']]
 before={str(p):b.sha(p) for p in paths};b.build();assert before=={str(p):b.sha(p) for p in paths}
 blueprint_count,tool_count=b.protected()
 b.dump(b.D/'registry_contoh_r05_25_27.json',{'coverage':'Subset fixtures only; not all299 examples/claims. Cyclic and exponent grids do not prove general theorems.','fixtures':fixtures})
 b.dump(b.D/'graf_keterkaitan_r05_25_27.json',graph)
 report={'phase':'PEMBANGUNAN_BUKU25_27','status':'PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN','baseline_commit':b.baseline()['commit'],'books':{str(s['number']):{'bab':len(s['chapters']),'brief':sum(len(c['units']) for c in s['chapters']),'pola':[len(c['units']) for c in s['chapters']],'target_sha256':b.sha(b.ROOT/s['target'])} for s in ss},'fixtures':len(fixtures),'mutants_rejected':mutants,'protected_blueprints':blueprint_count,'protected_existing_tools':tool_count,'idempotent_files':len(paths),'graph_edges':len(graph['consumer_edges']),'missing_backlinks':0,'forward_tools':0,'export_independent':False,'limits':'Fixture subset and declarative graph; no machine proof of Tor/Ext independence, Nullstellensatz or all examples.'}
 b.dump(b.D/'hasil_pembangunan_r05_25_27.json',report);print(report)
if __name__=='__main__':run()
