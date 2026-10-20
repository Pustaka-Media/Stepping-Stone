"""Model exact terpilih; seluruh assertions dieksekusi Python,bukan Sage/GAP/Lean."""
from fractions import Fraction as F
from itertools import product,permutations
from math import gcd,comb

def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def mat(a):return tuple(tuple(F(x) for x in r) for r in a)
def mm(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def add(a,b):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def sc(c,a):return tuple(tuple(c*x for x in r) for r in a)
def tr(a):return sum(a[i][i] for i in range(len(a)))
def br(a,b):return add(mm(a,b),sc(-1,mm(b,a)))
def rank(a):
 a=[list(r) for r in a];r=0
 for j in range(len(a[0])):
  i=next((i for i in range(r,len(a)) if a[i][j]),None)
  if i is None:continue
  a[r],a[i]=a[i],a[r];c=a[r][j];a[r]=[x/c for x in a[r]]
  for i in range(len(a)):
   if i!=r:
    c=a[i][j];a[i]=[x-c*y for x,y in zip(a[i],a[r])]
  r+=1
 return r

def run():
 out=[]
 def ck(uid,a,z,scope):
  assert a==z,(uid,a,z);out.append({'id':uid,'actual':a,'expected':z,'scope':scope})
 # Tensor basis and matrix models.
 ck('tensor-basis-dim',2*3,6,'B29-05D')
 ck('nonpure-I2',rank(eye(2)),2,'B29-08C/17B')
 P=mat([[1,1],[0,1]]);Pt=tuple(zip(*P));ck('form-congruence',mm(Pt,P),mat([[1,1],[1,2]]),'B29-09B')
 ck('outer-product',tuple(tuple(x*y for y in [3,4]) for x in [1,2]),((3,4),(6,8)),'B29-17A')
 ck('symmetric-cubic',comb(2+3-1,3),4,'B29-11C')
 # Subset exterior model,bilinear extension supplied explicitly.
 def wedge(a,b,p=0):
  z={}
  for i,x in a.items():
   for j,y in b.items():
    if i&j:continue
    inv=sum(1 for r in range(i.bit_length()) for s in range(j.bit_length()) if (i>>r)&1 and (j>>s)&1 and r>s)
    z[i|j]=z.get(i|j,0)+x*y*(-1)**inv
  if p:z={i:x%p for i,x in z.items()}
  return {i:x for i,x in z.items() if x}
 def contract(a,i):
  z={}
  for mask,c in a.items():
   if mask&(1<<i):z[mask^(1<<i)]=c*(-1)**((mask&((1<<i)-1)).bit_count())
  return z
 for n,p in product(range(1,5),[0,2]):
  bs=[{i:1} for i in range(1<<n)];ck(f'wedge-assoc-n{n}-p{p}',all(wedge(wedge(a,b,p),c,p)==wedge(a,wedge(b,c,p),p) for a,b,c in product(bs,repeat=3)),True,'B29-14B finite basis models')
  ck(f'wedge-dimension-n{n}-p{p}',[sum(i.bit_count()==r for i in range(1<<n)) for r in range(n+1)],[comb(n,r) for r in range(n+1)],'B29-14D finite models')
  for j,v in enumerate(product([-1,0,1],repeat=n)):
   a={1<<i:x for i,x in enumerate(v) if x};ck(f'wedge-square-n{n}-p{p}-v{j}',wedge(a,a,p),{},'B29-13A/14C finite vector samples')
 ck('wedge-expansion',wedge({1:1,2:1},{2:1,4:1}),{3:1,5:1,6:1},'B29-14E')
 ck('contraction-epsilon2',contract({7:1},1),{5:-1},'B29-16B')
 for i,m in product(range(3),range(8)):ck(f'contraction-square-{i}-{m}',contract(contract({m:1},i),i),{},'B29-16D')
 # Jacobi formal associative words: this cancellation is universal under word evaluation.
 def pm(a,b):
  z={}
  for u,x in a.items():
   for v,y in b.items():z[u+v]=z.get(u+v,0)+x*y
  return {u:x for u,x in z.items() if x}
 def pa(a,b,c=1):
  z=dict(a)
  for u,x in b.items():z[u]=z.get(u,0)+c*x
  return {u:x for u,x in z.items() if x}
 def pb(a,b):return pa(pm(a,b),pm(b,a),-1)
 x,y,z=[{(a,):1} for a in 'xyz'];ck('Jacobi-formal-words',pa(pa(pb(x,pb(y,z)),pb(y,pb(z,x))),pb(z,pb(x,y))),{},'B30-02B formal polynomial cancellation')
 e=mat([[0,1],[0,0]]);f=mat([[0,0],[1,0]]);h=mat([[1,0],[0,-1]])
 ck('sl2-he',br(h,e),sc(2,e),'B30-13A');ck('sl2-hf',br(h,f),sc(-2,f),'B30-13A');ck('sl2-ef',br(e,f),h,'B30-13A')
 for i,(a,b,c) in enumerate(product([e,f,h],repeat=3)):ck(f'sl2-Jacobi-{i}',add(add(br(a,br(b,c)),br(b,br(c,a))),br(c,br(a,b))),sc(0,h),'B30-13F basis check,char0')
 for m in range(7):
  E=[[0]*(m+1) for _ in range(m+1)];Q=[[0]*(m+1) for _ in range(m+1)];H=[[0]*(m+1) for _ in range(m+1)]
  for i in range(m+1):
   H[i][i]=m-2*i
   if i:E[i-1][i]=i
   if i<m:Q[i+1][i]=m-i
  E,Q,H=map(mat,[E,Q,H]);ck(f'poly{m}-he',br(H,E),sc(2,E),'B30-17D');ck(f'poly{m}-hf',br(H,Q),sc(-2,Q),'B30-17D');ck(f'poly{m}-ef',br(E,Q),H,'B30-17D')
 def hb(a,b):return(0,0,a[0]*b[1]-a[1]*b[0])
 def D(a):return(a[0],a[1],2*a[2])
 for i,(a,b) in enumerate(product([(1,0,0),(0,1,0),(0,0,1)],repeat=2)):ck(f'H-derivation-{i}',D(hb(a,b)),tuple(x+y for x,y in zip(hb(D(a),b),hb(a,D(b)))),'B30-11E')
 # S3 convention ex -> e_gx; standard matrices from sum-zero basis.
 G=list(permutations(range(3)));id=tuple(range(3));compose=lambda a,b:tuple(a[b[i]] for i in range(3));inv=lambda a:tuple(a.index(i) for i in range(3));sgn=lambda g:(-1)**sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))
 def nat(g):return mat([[int(i==g[j]) for j in range(3)] for i in range(3)])
 def std(g):
  a=[0]*3;b=[0]*3;a[g[0]]+=1;a[g[1]]-=1;b[g[1]]+=1;b[g[2]]-=1
  return mat([[a[0],b[0]],[-a[2],-b[2]]])
 for i,(g,t) in enumerate(product(G,repeat=2)):ck(f'S3-hom-{i}',mm(std(g),std(t)),std(compose(g,t)),'B31-14C')
 r=(1,2,0);s=(1,0,2);ck('standard-R',std(r),mat([[0,-1],[1,-1]]),'B31-14B');ck('standard-S',std(s),mat([[-1,1],[0,1]]),'B31-14B')
 chars=[[F(1) for g in G],[F(sgn(g)) for g in G],[tr(std(g)) for g in G]]
 inner=lambda a,b:sum(x*y for x,y in zip(a,b))/6
 for i,j in product(range(3),repeat=2):ck(f'S3-inner-{i}-{j}',inner(chars[i],chars[j]),F(i==j),'B31-11A actual real-valued rows')
 permchar=[tr(nat(g)) for g in G];regchar=[F(6 if g==id else 0) for g in G]
 ck('S3-perm-decomposition',[inner(a,permchar) for a in chars],[1,0,1],'B31-11B')
 ck('S3-reg-decomposition',[inner(a,regchar) for a in chars],[1,1,2],'B31-12C')
 ck('S3-tensor-decomposition',[inner(a,[v*v for v in chars[2]]) for a in chars],[1,1,1],'B31-14E')
 ordinary=mat([[1,0,0],[0,1,0],[-1,-1,0]]);avg=sc(F(0),eye(3))
 for g in G:avg=add(avg,sc(F(1,6),mm(mm(nat(g),ordinary),nat(inv(g)))))
 ck('Maschke-average-plane',avg,mat([[F(2,3),F(-1,3),F(-1,3)],[F(-1,3),F(2,3),F(-1,3)],[F(-1,3),F(-1,3),F(2,3)]]),'B31-06B/D')
 def reg(g):return mat([[int(G[i]==compose(g,G[j])) for j in range(6)] for i in range(6)])
 projectors=[]
 for i,d in enumerate([1,1,2]):
  A=sc(F(0),eye(6))
  for g in G:A=add(A,sc(F(d,6)*chars[i][G.index(inv(g))],reg(g)))
  projectors.append(A);ck(f'central-idempotent-{i}',mm(A,A),A,'B31-19B');ck(f'central-rank-{i}',rank(A),[1,1,4][i],'B31-19E')
 ck('central-sum',add(add(projectors[0],projectors[1]),projectors[2]),eye(6),'B31-19C')
 for i,j in product(range(3),repeat=2):
  if i!=j:ck(f'central-orthogonal-{i}-{j}',mm(projectors[i],projectors[j]),sc(0,eye(6)),'B31-19C')
 H=[id,s];reps=[];cosets=[]
 for g in G:
  C={compose(g,h) for h in H}
  if C not in cosets:cosets.append(C);reps.append(g)
 for signflag in [False,True]:
  chi=[]
  for g in G:
   A=[[0]*3 for _ in range(3)]
   for j,t in enumerate(reps):
    gt=compose(g,t);i=next(i for i,C in enumerate(cosets) if gt in C);hh=compose(inv(reps[i]),gt);A[i][j]=sgn(hh) if signflag else 1
   chi.append(tr(A))
  ck('Ind-C2-'+str(signflag),[inner(a,chi) for a in chars],[0,1,1] if signflag else [1,0,1],'B31-17E actual coset matrices')
  for i,a in enumerate(chars):ck(f'reciprocity-{signflag}-{i}',inner(chi,a),sum(F(sgn(h) if signflag else 1)*a[G.index(h)] for h in H)/2,'B31-17D S3/C2 example')
 J=mat([[1,1],[0,1]]);ck('modular-C2-square',tuple(tuple(int(x)%2 for x in row) for row in mm(J,J)),((1,0),(0,1)),'B31-06E')
 ck('modular-C2-fixed',[v for v in product(range(2),repeat=2) if ((v[0]+v[1])%2,v[1])==v],[(0,0),(1,0)],'B31-06E no independent fixed complement')
 # Powerset models and all maps of small nonempty finite sets.
 for n in range(1,5):
  N=1<<n;top=N-1
  ck(f'Boolean-D-{n}',all((a&(b|c))==((a&b)|(a&c)) for a,b,c in product(range(N),repeat=3)),True,'B32-01D finite models')
  ck(f'Boolean-ring-{n}',all((a&(b^c))==((a&b)^(a&c)) for a,b,c in product(range(N),repeat=3)),True,'B32-16B finite models')
  for A in range(N):
   q=lambda S:S&(top^A)
   ck(f'quotient-card-{n}-{A}',len({q(S) for S in range(N)}),1<<(n-A.bit_count()),'B32-09E includes singleton quotient')
   ck(f'quotient-rel-{n}-{A}',all((((S^T)&(top^A))==0)==(q(S)==q(T)) for S,T in product(range(N),repeat=2)),True,'B32-09A/E')
 for x,y in product(range(1,4),repeat=2):
  for idx,u in enumerate(product(range(x),repeat=y)):
   image=[sum(1<<j for j in range(y) if S&(1<<u[j])) for S in range(1<<x)]
   ck(f'inverse-image-hom-{x}-{y}-{idx}',all(image[a&b]==(image[a]&image[b]) and image[a|b]==(image[a]|image[b]) for a,b in product(range(1<<x),repeat=2)),True,'B32-14A/B small models')
   ck(f'inverse-image-inj-{x}-{y}-{idx}',len(set(image))==len(image),len(set(u))==x,'B32-14D')
   ck(f'inverse-image-surj-{x}-{y}-{idx}',len(set(image))==1<<y,len(set(u))==y,'B32-14E')
 for a,b in product([0,1],repeat=2):
  nand=lambda x,y:1-(x&y)
  ck(f'NAND-OR-{a}-{b}',nand(nand(a,a),nand(b,b)),a|b,'B32-19C')
  ck(f'switch-reduction-{a}-{b}',(a|b)&(a|(1-b))&(a|b),a,'B32-18E')
 for s,a,b in product([0,1],repeat=3):ck(f'MUX-{s}-{a}-{b}',(s&a)|((1-s)&b),a if s else b,'B32-20A')
 # Lattice operations recovered only from a relation.
 def model(xs,le):
  def meet(a,b):
   C=[x for x in xs if le(x,a) and le(x,b)];z=[x for x in C if all(le(t,x) for t in C)];assert len(z)==1;return z[0]
  def join(a,b):
   C=[x for x in xs if le(a,x) and le(b,x)];z=[x for x in C if all(le(x,t) for t in C)];assert len(z)==1;return z[0]
  return meet,join
 models=[('chain3',list(range(3)),lambda a,b:a<=b,True,True),('D12',[1,2,3,4,6,12],lambda a,b:b%a==0,True,True),('M3',list(range(5)),lambda a,b:a==b or a==0 or b==4,False,True),('N5',list(range(5)),lambda a,b:a==b or a==0 or b==4 or(a==1 and b==2),False,False)]
 for name,xs,le,dist,mod in models:
  meet,join=model(xs,le)
  ck(name+'-distributive',all(meet(a,join(b,c))==join(meet(a,b),meet(a,c)) for a,b,c in product(xs,repeat=3)),dist,'B33-12/14 finite models')
  ck(name+'-modular',all(join(a,meet(b,c))==meet(join(a,b),c) for a,b,c in product(xs,repeat=3) if le(a,c)),mod,'B33-13/14 finite models')
  if dist:
   zero=next(a for a in xs if all(le(a,b) for b in xs));J=[a for a in xs if a!=zero and all(join(b,c)!=a or a in (b,c) for b,c in product(xs,repeat=2))]
   Ds=[{J[i] for i in range(len(J)) if mask>>i&1} for mask in range(1<<len(J))];Ds=[S for S in Ds if all(not le(a,b) or a in S for b in S for a in J)];ims=[{j for j in J if le(j,x)} for x in xs]
   ck(name+'-Birkhoff-onto',all(S in ims for S in Ds) and len(ims)==len(Ds),True,'B33-17 finite models')
  if name=='M3':ck('M3-complement-a',[x for x in xs if meet(1,x)==0 and join(1,x)==4],[2,3],'B33-14B')
  if name=='chain3':ck('chain3-complement-a',[x for x in xs if meet(1,x)==0 and join(1,x)==2],[],'B33-11D')
 # Congruences: enumerate all set partitions of small labelled lattices.
 for name,xs,le,_,_ in [models[0],models[2]]:
  meet,join=model(xs,le);n=len(xs);parts=[v for v in product(range(n),repeat=n) if v[0]==0 and all(v[i]<=1+max(v[:i]) for i in range(1,n))];valid=[]
  for v in parts:
   if all(v[meet(a,c)]==v[meet(b,d)] and v[join(a,c)]==v[join(b,d)] for a,b,c,d in product(xs,repeat=4) if v[a]==v[b] and v[c]==v[d]):valid.append(v)
  ck(name+'-partition-count',len(parts),5 if n==3 else 52,'B33-09 finite partition enumeration')
  ck(name+'-congruence-count',len(valid),4 if n==3 else 2,'B33-09/10 exact models only')
  if n==3:ck('chain-nonconvex-rejected',(0,1,0) in valid,False,'B33-09B')
 meet,join=model(list(range(3)),lambda a,b:a<=b);f=(0,1,1)
 ck('chain-zero-kernel-hom',all(f[meet(a,b)]==min(f[a],f[b]) and f[join(a,b)]==max(f[a],f[b]) for a,b in product(range(3),repeat=2)),True,'B33-08E')
 ck('chain-zero-kernel-noninjective',([i for i in range(3) if f[i]==0],len(set(f))),([0],2),'B33-08E')
 # Closure induced by identifying points0,1 but not2.
 def close(a):return (a|3) if a&3 else a
 ck('closure-extensive-idempotent',all((a&close(a))==a and close(close(a))==close(a) for a in range(8)),True,'B33-19A/20D')
 ck('closure-monotone',all((close(a)&close(b))==close(a) for a,b in product(range(8),repeat=2) if a&b==a),True,'B33-19A/20D')
 ck('closure-fixed',[a for a in range(8) if close(a)==a],[0,3,4,7],'B33-19E/20D')
 # Exhaust all monotone endomaps of small chains and reproduce Tarski both bounds.
 for n in range(1,5):
  for idx,f in enumerate(product(range(n),repeat=n)):
   if list(f)!=sorted(f):continue
   pre=[x for x in range(n) if f[x]<=x];post=[x for x in range(n) if x<=f[x]];fixed=[x for x in range(n) if f[x]==x]
   ck(f'Tarski-{n}-{idx}',[min(pre),max(post)],[min(fixed),max(fixed)],'B33-21 finite chains only')
 return out
