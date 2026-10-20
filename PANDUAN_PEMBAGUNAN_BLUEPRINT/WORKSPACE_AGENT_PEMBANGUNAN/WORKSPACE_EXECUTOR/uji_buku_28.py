"""Regresi struktur/kontrak dan model hingga terpilih; bukan pembuktian umum.
Enumerator independen memakai tabel, partisi, tuple; tidak menjalankan Lean/GAP/Sage.
"""
from copy import deepcopy
from itertools import product,combinations
import html
import json
import re
import subprocess
import hashlib
import bangun_buku_28 as b

def read_target(text):
 """Line parser layout H1/H2, nesting Bab/Subbab dan tujuh label, tanpa render()."""
 lines=text.splitlines();assert lines[0]=='# '+b.baseline()['title'];assert lines[1]=='';assert lines[2]=='## Daftar Bab Buku 28'
 assert sum(x.startswith('# ') for x in lines)==1;assert sum(x.startswith('## ') for x in lines)==1
 stack=[];chapters=[];current=None
 for line in lines[3:]:
  if not line:continue
  if line=='<details>':
   assert len(stack)<2;node={'summary':None,'note':None,'labels':{},'briefs':0,'units':[]};stack.append(node)
  elif line=='</details>':
   assert stack;node=stack.pop();assert node['summary'] and node['note']
   if stack:
    assert node['briefs']==1 and list(node['labels'])==b.LABELS;assert not node['units'];stack[-1]['units'].append(node)
   else:
    assert node['briefs']==0 and not node['labels'] and node['units'];chapters.append(node)
  elif line.startswith('<summary>'):
   assert stack and stack[-1]['summary'] is None
   m=re.fullmatch(r'<summary><strong>(.+)</strong></summary>',line);assert m;stack[-1]['summary']=html.unescape(m[1])
  elif line.startswith('**Catatan:** '):
   assert stack and stack[-1]['note'] is None;stack[-1]['note']=html.unescape(line[len('**Catatan:** '):])
  elif line=='**Brief:**':
   assert len(stack)==2;stack[-1]['briefs']+=1
  elif line.startswith('- **'):
   assert len(stack)==2 and stack[-1]['briefs']==1;m=re.fullmatch(r'- \*\*(.+):\*\* (.+)',line);assert m
   assert m[1] not in stack[-1]['labels'];stack[-1]['labels'][m[1]]=html.unescape(m[2])
  else:raise AssertionError(('unexpected layout content',line))
 assert not stack
 for i,c in enumerate(chapters,1):
  assert c['summary'].startswith(f'Bab {i}: ')
  for j,u in enumerate(c['units']):assert u['summary'].startswith(chr(65+j)+'. ')
 return chapters

def partitions(n):
 def rec(a):
  if len(a)==n:yield tuple(a);return
  for k in range(max(a,default=-1)+2):yield from rec(a+[k])
 yield from rec([])
def associative(t):
 n=len(t);return all(t[t[x][y]][z]==t[x][t[y][z]] for x,y,z in product(range(n),repeat=3))
def congruence(t,p):
 n=len(t);return all(p[t[x][y]]==p[t[u][v]] for x,y,u,v in product(range(n),repeat=4) if p[x]==p[u] and p[y]==p[v])
def relation(p):return {(a,c) for a,c in product(range(len(p)),repeat=2) if p[a]==p[c]}
def quotient(t,p):
 n=len(t);k=max(p)+1;out=[[None]*k for _ in range(k)]
 for a,c in product(range(n),repeat=2):
  v=p[t[a][c]];old=out[p[a]][p[c]];assert old in (None,v);out[p[a]][p[c]]=v
 return out

def finite_fixtures():
 cases=[]
 def ck(uid,got,want,units):
  assert got==want,(uid,got,want);cases.append({'id':uid,'hasil':got,'harapan':want,'units':units,'status':'PASS_MODELS_TERBATAS'})
 ck('leftzero-2',[[i for j in range(2)] for i in range(2)],[[0,0],[1,1]],['B28-01B','B28-01D'])
 tr=[[min(3,a+c) for c in range(4)] for a in range(4)];p=(0,1,1,2)
 ck('partisi-bukan-kongruensi',[p[1]==p[2],p[tr[1][1]]==p[tr[2][1]]],[True,False],['B28-08C'])
 ck('mod3-kompatibel',all((a+c)%3==((a%3)+(c%3))%3 for a,c in product(range(12),repeat=2)),True,['B28-08A'])
 ck('mod6-ke-mod3',[(a%6)%3 for a in range(12)],[a%3 for a in range(12)],['B28-18D'])
 ck('mod3-ke-mod6-gagal',[0%3==3%3,0%6==3%6],[True,False],['B28-09C','B28-18D'])
 ck('shift-invers-sepihak',[(max((x+1)-1,0),max(x-1,0)+1) for x in range(4)],[(0,1),(1,1),(2,2),(3,3)],['B28-04C'])
 count={};cong_count=0;ideal_count=0
 for n in (1,2,3):
  count[str(n)]=0
  for entries in product(range(n),repeat=n*n):
   t=[entries[i*n:(i+1)*n] for i in range(n)]
   if not associative(t):continue
   ix=count[str(n)];count[str(n)]+=1;tag=f'S{n}-{ix}'
   E=set(range(n));subsets=[set(c) for size in range(1,n+1) for c in combinations(E,size)]
   closed=[A for A in subsets if all(t[a][c] in A for a,c in product(A,repeat=2))]
   closure_ok=True
   for A in subsets:
    C=set(A)
    while True:
     nxt=C|{t[a][c] for a,c in product(C,repeat=2)}
     if nxt==C:break
     C=nxt
    expected=set.intersection(*(B for B in closed if A<=B));closure_ok &= C==expected
   ck(tag+'-generation',closure_ok,True,['B28-05C','B28-05D'])
   ids=[e for e in E if all(t[e][x]==x==t[x][e] for x in E)]
   if ids:one=ids[0];u=t;N=n
   else:
    one=n;N=n+1;u=[list(row)+[i] for i,row in enumerate(t)]+[list(range(n+1))]
   # L_a as transformations of S¹, composition from right.
   L=[[u[a][x] for x in range(N)] for a in E]
   faithful=len(set(map(tuple,L)))==n
   homo=all([L[a][L[c][x]] for x in range(N)]==L[t[a][c]] for a,c in product(E,repeat=2))
   ck(tag+'-regular',[faithful,homo],[True,True],['B28-14C','B28-14D'])
   # Forced unitization, even when S already has its own identity.
   forced=[list(row)+[i] for i,row in enumerate(t)]+[list(range(n+1))]
   morphisms=[f for f in product(range(n+1),repeat=n) if all(f[t[a][c]]==forced[f[a]][f[c]] for a,c in product(E,repeat=2))]
   extension_ok=True;factor_ok=True
   for f in morphisms:
    h=f+(n,)
    extension_ok &= all(h[forced[a][c]]==forced[h[a]][h[c]] for a,c in product(range(n+1),repeat=2)) and h[n]==n
    p=tuple(sorted(set(f)).index(x) for x in f);assert congruence(t,p);qt=quotient(t,p)
    vals=sorted(set(f));factor_ok &= len(vals)==len(qt) and all(vals[qt[a][c]]==forced[vals[a]][vals[c]] for a,c in product(range(len(vals)),repeat=2))
   ck(tag+'-unitization-and-kernel',[associative(forced),extension_ok,factor_ok],[True,True,True],['B28-02C','B28-02D','B28-06E','B28-09D'])

   if ids:
    unit=[a for a in E if any(t[a][x]==one==t[x][a] for x in E)]
    cancel=all(len({t[a][x] for x in E})==n and len({t[x][a] for x in E})==n for a in E)
    ck(tag+'-finite-cancel',not cancel or len(unit)==n,True,['B28-04E'])
   powers_ok=True
   for a in E:
    values=[];x=a
    while x not in values:values.append(x);x=t[x][a]
    m=values.index(x)+1;r=len(values)-m+1
    def pw(k):
     assert k>=1
     return values[k-1] if k<=len(values) else values[m-1+(k-m)%r]
    powers_ok &= all(t[pw(i)][pw(j)]==pw(i+j) for i,j in product(range(1,2*n+3),repeat=2))
    idem=[v for v in values if t[v][v]==v];k=((m+r-1)//r)*r
    powers_ok &= len(idem)==1 and idem==[pw(k)]
    tail=set(values[m-1:]);e=pw(k)
    powers_ok &= all(t[e][x]==x==t[x][e] and any(t[x][y]==e==t[y][x] for y in tail) for x in tail)
   ck(tag+'-powers',powers_ok,True,['B28-03A','B28-15B','B28-15C','B28-15D','B28-15E'])
   ps=[p for p in partitions(n) if congruence(t,p)];cong_count+=len(ps)
   ck(tag+'-quotients',all(associative(quotient(t,p)) for p in ps),True,['B28-09A'])
   rels=[relation(p) for p in ps]
   def cg(R):return set.intersection(*(r for r in rels if R<=r))
   join_ok=all(cg(r|s) in rels and (r&s) in rels for r,s in product(rels,repeat=2))
   ck(tag+'-congruence-closure',join_ok,True,['B28-10A','B28-10B','B28-10C'])
   ideals=[A for A in subsets if all(t[x][a] in A and t[a][x] in A for x,a in product(E,A))];ideal_count+=len(ideals)
   rees_ok=True
   for A in ideals:
    labels=[0 if x in A else x+1 for x in E];normalized=tuple(sorted(set(labels)).index(x) for x in labels)
    rees_ok &= congruence(t,normalized) and associative(quotient(t,normalized))
   ck(tag+'-rees',rees_ok,True,['B28-11C','B28-11D'])
   left=[{u[x][a] for x in range(N)} for a in E];right=[{u[a][x] for x in range(N)} for a in E]
   two=[{u[u[x][a]][y] for x,y in product(range(N),repeat=2)} for a in E]
   # Witness characterization and L/R imply J, all evaluated from independent ideal sets.
   ok=all((left[a]<=left[c])==any(u[x][c]==a for x in range(N)) for a,c in product(E,repeat=2))
   ok &= all(not (left[a]==left[c] or right[a]==right[c]) or two[a]==two[c] for a,c in product(E,repeat=2))
   ck(tag+'-green',ok,True,['B28-16A','B28-16B','B28-16C'])
   if all(t[a][a]==a and t[a][c]==t[c][a] for a,c in product(E,repeat=2)):
    le=lambda a,c:t[a][c]==a
    order=all(le(a,a) for a in E) and all(not(le(a,c) and le(c,a)) or a==c for a,c in product(E,repeat=2))
    order &= all(not(le(a,c) and le(c,z)) or le(a,z) for a,c,z in product(E,repeat=3))
    meet=all(le(t[a][c],a) and le(t[a][c],c) and all(not(le(z,a) and le(z,c)) or le(z,t[a][c]) for z in E) for a,c in product(E,repeat=2))
    ck(tag+'-semilattice',[order,meet],[True,True],['B28-17B'])
 ck('labelled-semigroups-count',count,{'1':1,'2':8,'3':113},['B28-01C'])
 ck('truncated-associative',associative(tr),True,['B28-18A'])
 ck('rees-truncated-table',quotient(tr,(0,1,2,2)),[[0,1,2],[1,2,2],[2,2,2]],['B28-11D','B28-18A'])
 X=list(product(range(2),repeat=2));comp=lambda f,g:tuple(f[g[x]] for x in range(2))
 swap=(1,0);c0=(0,0);identity=(0,1)
 ck('transform-noncommute',[comp(swap,c0),comp(c0,swap)],[(1,1),(0,0)],['B28-14A'])
 ck('power-product-fails',[comp(comp(swap,c0),comp(swap,c0)),comp(comp(swap,swap),comp(c0,c0))],[(1,1),(0,0)],['B28-03F'])
 ck('transformation-units',[f for f in X if any(comp(f,g)==identity==comp(g,f) for g in X)],[(0,1),(1,0)],['B28-14B'])
 rect=[[(a//2)*2+(c%2) for c in range(4)] for a in range(4)]
 ck('rectangular-band-assoc',associative(rect),True,['B28-17C'])
 ck('rectangular-band-identities',[e for e in range(4) if all(rect[e][x]==x==rect[x][e] for x in range(4))],[],['B28-17C'])
 # Explicit finite normal-form checks, not a general word-problem solver.
 tuples=[t for n in range(6) for t in product('ab',repeat=n)]
 def sorted_form(w):
  w=list(w)
  inversions=lambda w:sum(w[i]=='b' and w[j]=='a' for i in range(len(w)) for j in range(i+1,len(w)))
  while any(w[i:i+2]==['b','a'] for i in range(len(w)-1)):
   i=next(i for i in range(len(w)-1) if w[i:i+2]==['b','a']);old=inversions(w);w[i:i+2]=['a','b'];assert inversions(w)==old-1
  return tuple(w)
 ck('commuting-normalform-steps',all(sorted_form(w)==tuple('a'*w.count('a')+'b'*w.count('b')) for w in tuples),True,['B28-13E'])
 ck('free-evaluation',sum({'a':1,'b':2}[a] for a in 'abba'),6,['B28-12C'])
 red=lambda n:0 if n==0 else 1+(n-1)%2
 three=[[red(a+c) for c in range(3)] for a in range(3)]
 ck('a3-eq-a-model',three,[[0,1,2],[1,2,1],[2,1,2]],['B28-13D'])
 ck('a3-eq-a-assoc',associative(three),True,['B28-13D'])
 ck('a3-eq-a-idempotents',[a for a in range(3) if three[a][a]==a],[0,2],['B28-15D'])
 ck('monotone-not-meet',[int(1!=0),int(2!=0),int((1&2)!=0)],[1,1,0],['B28-17D'])
 return cases,{'labelled_semigroups':count,'congruences_checked':cong_count,'two_sided_ideals_checked':ideal_count,'free_tuples_length_at_most':5,'free_tuples_checked':len(tuples)}

def run():
 s,g=b.validate();cs=read_target((b.ROOT/s['target']).read_text());units={u['id']:u for c in s['chapters'] for u in c['units']}
 bs=b.baseline();old_target=subprocess.check_output(['git','show',bs['commit']+':'+s['target']],cwd=b.ROOT)
 assert old_target.decode()==bs['skeleton'] and hashlib.sha256(old_target).hexdigest()==bs['skeleton_sha256']
 research=json.loads((b.D/'bekal_riset_buku_28.json').read_text());assert research['izin_membangun'] is False
 assert research['sha_target_sebelum']==bs['skeleton_sha256'];assert research['judul_asli']==s['title'];assert research['batas_asli']==s['original_bounds']
 source=json.loads((b.D/'sumber_pembangunan_buku_28.json').read_text());review=json.loads((b.D/'review_authoring_buku_28.json').read_text())
 assert source['target_hash']==review['target_sha256']==b.sha(b.ROOT/s['target'])
 assert source['field_hash']==review['field_sha256']==b.sha(b.D/'field_brief_buku_28.txt')
 assert {uid for c in review['chapters'] for uid in c['unit_ids']}==set(units)
 assert set(review['critical_units'])<=set(units)

 for i,(actual,c) in enumerate(zip(cs,s['chapters']),1):
  assert actual['summary']==f'Bab {i}: '+c['title'];assert actual['note']==c['note'];assert len(actual['units'])==len(c['units'])
  for j,(target,u) in enumerate(zip(actual['units'],c['units'])):
   assert target['summary']==chr(65+j)+'. '+u['title'];assert target['labels']==u['brief']
   assert target['note']==u['note']+f' ID {u["id"]}; peran {u["role"]}.'
 assert len(cs)==len(s['chapters'])
 # Semantic anchors are editorial regression contracts only, not proof checking.
 contracts=b.CONTRACTS
 for uid,label,term in contracts:assert term in units[uid]['brief'][label]
 rejected=[]
 def bad(name,mutation,validator=b.check,source=s):
  z=deepcopy(source);mutation(z)
  try:validator(z)
  except (AssertionError,KeyError,IndexError):rejected.append(name)
  else:raise AssertionError('mutant accepted: '+name)
 bad('label_hilang',lambda z:z['chapters'][0]['units'][0]['brief'].pop('Tujuan'))
 bad('catatan_kosong',lambda z:z['chapters'][0]['units'][0].update(note=''))
 bad('batas_asli_berubah',lambda z:z.update(original_bounds='lain'))
 bad('nomor_buku_salah',lambda z:z.update(number=29))
 bad('subbab_kurang',lambda z:z['chapters'][0]['units'].clear())
 bad('bab_kurang',lambda z:z.update(chapters=z['chapters'][:17]))
 bad('id_salah',lambda z:z['chapters'][0]['units'][0].update(id='B28-99A'))
 bad('poin_kurang',lambda z:z['chapters'][0]['units'][0]['brief'].update({'Poin bahasan':'• Satu frasa'}))
 bad('poin_extreme_terpotong',lambda z:z['chapters'][0]['units'][0]['brief'].update({'Poin bahasan':'• Domain operasi; • Nilai tunggal; • Extreme'}))
 bad('alat_maju',lambda z:z['chapters'][0]['units'][0]['brief'].update({'Keterkaitan':'Alat: B28-02A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: mutant'}))
 bad('pemakai_tanpa_balik',lambda z:z['chapters'][0]['units'][0]['brief'].update({'Keterkaitan':'Alat: bekal dasar; Pemakai: B28-18E; Orientasi: tidak dinyatakan; Catatan: mutant'}))
 text=(b.ROOT/s['target']).read_text()
 for name,mutant in [('nesting_hilang',text.replace('</details>','',1)),('h2_salah',text.replace('## Daftar Bab Buku 28','## Daftar Bab Buku 29')),('wrapper_lama','<details>\n'+text+'\n</details>'),('metadata_render',text.replace('## Daftar Bab Buku 28','## Metadata Buku\n## Daftar Bab Buku 28'))]:
  try:read_target(mutant)
  except AssertionError:rejected.append(name)
  else:raise AssertionError('target mutant accepted: '+name)
 for uid,label,term in contracts:
  def remove_anchor(z):
   v={u['id']:u for c in z['chapters'] for u in c['units']}[uid]['brief'];v[label]=v[label].replace(term,'DIHAPUS')
  bad('anchor_dihapus_'+uid,remove_anchor)
 # Integrated input and output stability.
 paths=[b.ROOT/s['target'],b.D/'spec_buku_28.json',b.D/'export_buku_28.json',b.D/'graf_keterkaitan_buku_28.json'];before={str(p):b.sha(p) for p in paths};b.build();assert before=={str(p):b.sha(p) for p in paths}
 cases,coverage=finite_fixtures();known=set(units)
 assert all(set(c['units'])<=known for c in cases)
 b.dump(b.D/'registry_contoh_buku_28.json',{'phase':'PEMBANGUNAN_BUKU28','coverage':coverage,'cases':cases,'limits':'Exhaustive model tables only at carrier sizes1–3; selected larger models, not all95 Brief examples or general proofs.'})
 result={'phase':'PEMBANGUNAN_BUKU28','status':'PASS_LOKAL_MENUNGGU_AUDITOR','baseline_commit':b.baseline()['commit'],'target_sha256':b.sha(b.ROOT/s['target']),'source_sha256':b.sha(b.D/'field_brief_buku_28.txt'),'chapters':len(cs),'briefs':len(units),'pattern':[len(c['units']) for c in s['chapters']],'empty_notes':0,'points_checked':sum(len(u['brief']['Poin bahasan'].split(';')) for u in units.values()),'fixtures':len(cases),'coverage':coverage,'mutants_rejected':rejected,'anchors_are_proof_checks':False,'target_parser':'Separate line parser; exact rendered labels checked against spec, not independent semantic review.','idempotent_files':len(paths),'protected':b.protected(),'graph_edges':len(g['consumer_edges']),'missing_backlinks':0,'forward_tools':0,'export_independent':False,'limits':'Finite models and syntax/anchors do not prove general normal forms, free universal property, or all semigroup statements. No Lean/Sage/GAP execution or independent audit.'}
 b.dump(b.D/'hasil_pembangunan_buku_28.json',result);print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':run()
