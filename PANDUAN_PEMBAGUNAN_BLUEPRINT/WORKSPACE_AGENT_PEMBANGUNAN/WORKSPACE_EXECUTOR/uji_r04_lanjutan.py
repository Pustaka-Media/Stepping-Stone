"""Cek exact terpilih dan parser layout, bukan theorem prover/audit independen."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import gcd
import html,json,re,subprocess
import bangun_r04_lanjutan as b

def parse(text,s):
 lines=text.splitlines();assert lines[:3]==['# '+s['title'],'',f'## Daftar Bab Buku {s["number"]}'];assert sum(x.startswith('## ') for x in lines)==1
 stack=[];cs=[]
 for line in lines[3:]:
  if not line:continue
  if line=='<details>':assert len(stack)<2;stack.append({'title':None,'note':None,'briefs':0,'brief':{},'units':[]})
  elif line=='</details>':
   assert stack;v=stack.pop();assert v['title'] and v['note']
   if stack:assert v['briefs']==1 and list(v['brief'])==b.LABELS;stack[-1]['units'].append(v)
   else:assert not v['brief'] and v['units'];cs.append(v)
  elif line.startswith('<summary>'):
   assert stack and stack[-1]['title'] is None;m=re.fullmatch(r'<summary><strong>(.+)</strong></summary>',line);assert m;stack[-1]['title']=html.unescape(m[1])
  elif line.startswith('**Catatan:** '):assert stack and stack[-1]['note'] is None;stack[-1]['note']=html.unescape(line[len('**Catatan:** '):])
  elif line=='**Brief:**':assert len(stack)==2;stack[-1]['briefs']+=1
  elif line.startswith('- **'):
   m=re.fullmatch(r'- \*\*(.+):\*\* (.+)',line);assert m and len(stack)==2 and m[1] not in stack[-1]['brief'];stack[-1]['brief'][m[1]]=html.unescape(m[2])
  else:raise AssertionError(('layout unknown',line))
 assert not stack and len(cs)==len(s['chapters'])
 for i,(a,c) in enumerate(zip(cs,s['chapters']),1):
  assert a['title']==f'Bab {i}: '+c['title'] and a['note']==c['note'] and len(a['units'])==len(c['units'])
  for j,(v,u) in enumerate(zip(a['units'],c['units'])):assert v['title']==chr(65+j)+'. '+u['title'] and v['note']==u['note'] and v['brief']==u['brief']
 return cs

def fixtures():
 out=[]
 def ck(uid,got,want,scope):
  assert got==want,(uid,got,want);out.append({'id':uid,'actual':got,'expected':want,'scope':scope})
 ck('bezout-integer',4*252-5*198,18,'B19-06C')
 ck('gcd-lcm',[gcd(72,90),72*90//gcd(72,90)],[18,360],'B19-13B/C')
 def gm(z,w):return(z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
 ck('Gaussian-division',tuple(x+y for x,y in zip(gm((3,1),(3,1)),(-1,-1))),(7,5),'B19-07C')
 for x,y in product(range(-6,7),repeat=2):
  z=(F(x,5),F(y,5));q=tuple((a+F(1,2)).numerator//(a+F(1,2)).denominator for a in z);err=sum((a-c)**2 for a,c in zip(z,q));ck(f'round-{x}-{y}',err<=F(1,2),True,'B19-07B/C finite grid only')
 # Symbolic rational arithmetic in Q(sqrt2,sqrt3), using basis1,a,b,ab.
 def add(x,y):return tuple(a+c for a,c in zip(x,y))
 def scale(c,x):return tuple(c*a for a in x)
 def mul(x,y):
  z=[F(0)]*4
  for i,j in product(range(4),repeat=2):z[i^j]+=x[i]*y[j]*(2 if i&j&1 else 1)*(3 if i&j&2 else 1)
  return tuple(z)
 one=(F(1),F(0),F(0),F(0));zero=(F(0),)*4;theta=(F(0),F(1),F(1),F(0));ti=(F(0),F(-1),F(1),F(0))
 ck('theta-inverse',mul(theta,ti),one,'B20-08D')
 t2=mul(theta,theta);ck('theta-polynomial',add(add(mul(t2,t2),scale(-10,t2)),one),zero,'B20-08E')
 def sigma(v,a,c):return tuple(x*(a if i&1 else 1)*(c if i&2 else 1) for i,x in enumerate(v))
 for ix,v in enumerate(product(range(-1,2),repeat=4)):
  ck('V4-fixed-a-'+str(ix),sigma(v,-1,1)==v,v[1]==v[3]==0,'B21-10C finite coordinate sample')
  ck('V4-fixed-both-'+str(ix),sigma(v,-1,-1)==v,v[1]==v[2]==0,'B21-10D finite coordinate sample')
 # Generic prime-field polynomial quotient; caller supplies known irreducible modulus.
 class K:
  def __init__(self,p,f):self.p=p;self.f=f;self.n=len(f)-1;self.q=p**self.n
  def digits(self,a):return [(a//self.p**i)%self.p for i in range(self.n)]
  def enc(self,a):return sum((v%self.p)*self.p**i for i,v in enumerate(a))
  def add(self,a,c):return self.enc([x+y for x,y in zip(self.digits(a),self.digits(c))])
  def mul(self,a,c):
   A=self.digits(a);C=self.digits(c);v=[0]*(2*self.n-1)
   for i,j in product(range(self.n),repeat=2):v[i+j]=(v[i+j]+A[i]*C[j])%self.p
   for i in range(len(v)-1,self.n-1,-1):
    z=v[i]
    for j in range(self.n+1):v[i-self.n+j]=(v[i-self.n+j]-z*self.f[j])%self.p
   return self.enc(v[:self.n])
  def pow(self,a,n):
   y=1
   while n:
    if n&1:y=self.mul(y,a)
    a=self.mul(a,a);n//=2
   return y
  def order(self,a):return next(i for i in range(1,self.q) if self.pow(a,i)==1)
  def tr(self,a):
   y=0
   for j in range(self.n):y=self.add(y,self.pow(a,self.p**j))
   return y
  def norm(self,a):return self.pow(a,(self.q-1)//(self.p-1))
 models=[('F4',2,[1,1,1]),('F8',2,[1,1,0,1]),('F9',3,[1,0,1]),('F16p',2,[1,1,0,0,1]),('F16n',2,[1,1,1,1,1])]
 ks={}
 for name,p,f in models:
  k=K(p,f);ks[name]=k
  ck(name+'-assoc',all(k.mul(k.mul(a,c),d)==k.mul(a,k.mul(c,d)) for a,c,d in product(range(k.q),repeat=3)),True,'B22-06 quotient model')
  ck(name+'-distributive',all(k.mul(a,k.add(c,d))==k.add(k.mul(a,c),k.mul(a,d)) for a,c,d in product(range(k.q),repeat=3)),True,'B22-06 quotient model')
  ck(name+'-inverse',all(k.mul(a,k.pow(a,k.q-2))==1 for a in range(1,k.q)),True,'B22-06D')
  ck(name+'-Frobenius',sorted(k.pow(a,p) for a in range(k.q)),list(range(k.q)),'B22-03D')
  ck(name+'-trace-image',sorted(set(k.tr(a) for a in range(k.q))),list(range(p)),'B22-18D')
  ck(name+'-norm-image',sorted(set(k.norm(a) for a in range(1,k.q))),list(range(1,p)),'B22-19C')
  ck(name+'-minpoly-orbit',all(k.pow(a,k.q)==a for a in range(k.q)),True,'B22-10A')
 ck('F4-relation',ks['F4'].mul(2,2),3,'B22-07B')
 ck('F4-trace-one',ks['F4'].tr(1),0,'B22-18C')
 ck('F9-generator-orders',[ks['F9'].order(3),ks['F9'].order(4)],[4,8],'B22-08D/E')
 ck('F9-trace-norm',[ks['F9'].tr(4),ks['F9'].norm(4)],[2,2],'B22-18E/19D')
 ck('quartic-orders',[ks['F16n'].order(2),ks['F16p'].order(2)],[5,15],'B22-14B/D')
 kp=ks['F16p'];kn=ks['F16n'];beta3=kp.pow(2,3)
 def iso(a):
  y=0
  for i,c in enumerate(kn.digits(a)):
   if c:y=kp.add(y,kp.pow(beta3,i))
  return y
 ck('F16-isomorphism',len({iso(a) for a in range(16)}),16,'B22-14E')
 ck('F16-isomorphism-products',all(iso(kn.mul(a,c))==kp.mul(iso(a),iso(c)) for a,c in product(range(16),repeat=2)),True,'B22-14E')
 ck('F16-fixed-F4',sorted(a for a in range(16) if kp.pow(a,4)==a),sorted([0,1,kp.pow(2,5),kp.pow(2,10)]),'B22-16E')
 ck('F16-fixed-F2',[a for a in range(16) if kp.pow(a,2)==a],[0,1],'B22-15')
 ck('quintic-signs',[x**5-4*x+2 for x in [-2,-1,0,1,2]],[-22,5,2,-1,26],'B21-18B signs only, not root count proof')
 def compose(p,q):return tuple(p[q[i]] for i in range(len(p)))
 from itertools import permutations
 # Any 5-cycle and transposition generate S5: compute subgroup in labelled model.
 c=(1,2,3,4,0);t=(1,0,2,3,4);seen={tuple(range(5))};front=list(seen)
 while front:
  a=front.pop()
  for g in [c,t]:
   v=compose(g,a)
   if v not in seen:seen.add(v);front.append(v)
 ck('S5-generated',len(seen),120,'B21-18D one labelled generating pair')
 ck('primitive-quartic-count',sum(gcd(i,15)==1 for i in range(15))//4,2,'B22-13C')
 return out

def main():
 ss,g=b.validate()
 for s in ss:parse((b.ROOT/s['target']).read_text(),s)
 rejected=[]
 def bad(name,f):
  z=deepcopy(ss);f(z)
  try:b.check(z)
  except (AssertionError,KeyError,IndexError):rejected.append(name)
  else:raise AssertionError('mutant accepted '+name)
 bad('label_hilang',lambda z:z[0]['chapters'][0]['units'][0]['brief'].pop('Tujuan'))
 bad('batas_asli_hilang',lambda z:z[0].update(original_bounds='lain'))
 bad('catatan_kosong',lambda z:z[0]['chapters'][0].update(note=''))
 bad('poin_terpotong',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Poin bahasan':'• Extreme; • Domain D; • Syarat nonnol'}))
 bad('id_salah',lambda z:z[0]['chapters'][0]['units'][0].update(id='B19-99A'))
 bad('subbab_kurang',lambda z:z[0]['chapters'][0].update(units=[]))
 bad('bab_kurang',lambda z:z[0].update(chapters=z[0]['chapters'][:17]))
 bad('alat_maju',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Keterkaitan':'Alat: B22-21E; Pemakai: tidak; Orientasi: tidak; Catatan: mutant'}))
 for uid,label,term in b.CONTRACTS:
  def remove(z):
   u={v['id']:v for s in z for c in s['chapters'] for v in c['units']}[uid];u['brief'][label]=u['brief'][label].replace(term,'DIHAPUS')
   for s in z:
    for c in s['chapters']:c['outcomes']=[v['brief']['Tujuan'] for v in c['units']]
  bad('anchor-'+uid,remove)
 for s in ss:
  text=(b.ROOT/s['target']).read_text()
  for name,mut in [('wrapper','<details>\n'+text),('nesting',text.replace('</details>','',1)),('h2',text.replace(f'## Daftar Bab Buku {s["number"]}','## Daftar Bab Buku 99'))]:
   try:parse(mut,s)
   except AssertionError:rejected.append(str(s['number'])+'-'+name)
   else:raise AssertionError(name)
 paths=[b.ROOT/s['target'] for s in ss]+[b.D/f'{k}_buku_{s["number"]}.json' for s in ss for k in ['spec','export']]+[b.D/'graf_keterkaitan_r04_19_22.json'];before={str(p):b.sha(p) for p in paths};b.build();assert before=={str(p):b.sha(p) for p in paths}
 cases=json.loads(json.dumps(fixtures(),default=lambda x:{'numerator':x.numerator,'denominator':x.denominator}));b.dump(b.D/'registry_contoh_r04_19_22.json',{'cases':cases,'limits':'Subset exact arithmetic and model checks; not every example of394 Brief, not proofs of Artin,closure or radical iff.'})
 result={'status':'PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN','phase':'PEMBANGUNAN_BUKU19_22','baseline_commit':b.baseline()['commit'],'books':{str(s['number']):{'chapters':len(s['chapters']),'briefs':sum(len(c['units']) for c in s['chapters']),'pattern':[len(c['units']) for c in s['chapters']],'target_sha256':b.sha(b.ROOT/s['target']),'cards_sha256':b.sha(b.D/f'cards_buku_{s["number"]}.txt')} for s in ss},'briefs':g['briefs'],'fixtures':len(cases),'mutants_rejected':rejected,'idempotent_files':len(paths),'protected_existing_files':b.protected(),'graph_edges':len(g['edges']),'graph_role':'Pedagogical sequence only; not complete/minimal theorem dependency graph.','empty_notes':0,'export_independent':False,'limits':'Shared notation/bounds within Bab; per-unit authored tasks/steps/examples. Parser checks syntax/value consistency, not mathematics. No Sage/GAP/Lean or independent audit.'}
 b.dump(b.D/'hasil_pembangunan_r04_19_22.json',result);print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
