"""Regresi koreksi terarah; bukan audit semantik seluruh 465 Brief."""
import hashlib
import itertools
import json
from fractions import Fraction as F
import re
import bangun_r03 as b

specs={n:b.read_fields(n) for n in range(12,17)}
def unit(ref):
    return specs[int(ref[1:3])]['chapters'][int(ref[4:6])-1]['subchapters'][ord(ref[-1])-65]
checks=[]
def check(name,value):
    assert value,name
    checks.append(name)

patches=json.loads((b.D/'koreksi_audit_r03.json').read_text())['perubahan']
check('124 unit koreksi terarah',len(patches)==124)
for ref,p in patches.items():
    u=unit(ref)
    check(ref+' sumber koreksi termuat',all(u['brief'][k]==v for k,v in p['brief'].items()))
for n,s in specs.items():
    b.check_spec(s)
    check(f'{n} metadata capaian konsisten',s['metadata']['hasil_belajar']==[[u['brief']['Tujuan'] for u in c['subchapters']] for c in s['chapters']])
    check(f'{n} roundtrip',b.parse_target(b.render(s),s)==s)
    text=b.render(s)
    check(f'{n} metadata proses terlarang tidak dirender',not re.search(r'(?i)ledger|struct\.xml|source awal|r03-an-double-case',text))
for c in specs[12]['chapters']:
    for u in c['subchapters']:
        p=u['brief']['Poin bahasan'].split('; • ')
        check(u['title']+' tiga poin berbeda',len(p)==3 and len(set(p))==3 and u['title'] not in p[0])
        check(u['title']+' tanpa template tujuan lama','pada pembahasan' not in u['brief']['Tujuan'])
# Product map onto (not proper image), kernel and coset representatives.
domain=list(itertools.product(range(2),range(4)))
phi=lambda x:(x[0],x[1]%2)
check('C2xC4 image empat unsur',len({phi(x) for x in domain})==4)
check('C2xC4 kernel dua unsur',[x for x in domain if phi(x)==(0,0)]==[(0,0),(0,2)])
check('dua wakil kelas sama',phi((1,1))==phi((1,3)))
check('integer kernel projection',all((x%6==0)==(x in range(-30,31,6)) for x in range(-30,31)))
check('kernel parity infinite truncation',all(((-1)**x==1)==(x%2==0) for x in range(-30,31)))
# Exhaustive finite S4 action and parity.
S4=list(itertools.permutations(range(4)))
sgn=lambda p:(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
check('S4 natural cardinalities',(len(S4),sum(p[0]==0 for p in S4),len({p[0] for p in S4}),sum(all(p[i]==i for i in range(4)) for p in S4))==(24,6,4,1))
check('S4 faithful nonfree',any(p!=(0,1,2,3) and p[0]==0 for p in S4))
check('sign kernel A4',sum(sgn(p)==1 for p in S4)==12 and {sgn(p) for p in S4}=={-1,1})
A4=[p for p in S4 if sgn(p)==1]
def mul(p,q):return tuple(p[q[i]] for i in range(len(p)))
e=tuple(range(4))
check('A4 delapan unsur orde tiga',sum(p!=e and mul(mul(p,p),p)==e for p in A4)==8)
# Independently enumerate candidate order-six subsets containing identity.
check('A4 tanpa subgroup orde6',not any(all(mul(x,y) in H for x in H for y in H) for t in itertools.combinations([p for p in A4 if p!=e],5) for H in [set(t)|{e}]))
def cycle(*cs):
    p=list(range(5))
    for c in cs:
        for x,y in zip(c,c[1:]+c[:1]):p[x-1]=y-1
    return tuple(p)
def inv(p):return tuple(p.index(i) for i in range(len(p)))
def product(*ps):
    p=tuple(range(5))
    for q in ps:p=mul(p,q)
    return p
sigma=cycle((1,2),(3,4));tau=cycle((1,2,3));mu=cycle((1,3,5))
delta=product(inv(sigma),tau,sigma,inv(tau))
check('commutator double transposition',delta==cycle((1,3),(2,4)))
check('label kelima',product(inv(mu),delta,mu,delta)==cycle((1,3,5)))
check('produk3-siklus benar',product(cycle((1,3,2)),cycle((1,3,4)))==sigma)
check('saran contoh audit tidak disalin salah',product(cycle((1,3,2)),cycle((1,4,2)))!=sigma)
for q in [F(-3),F(3,2),F(1,7)]:
    check('determinant preimage '+str(q),q*1-0*0==q and q!=0)
check('ketergantungan Cauchy','B15-12B' in unit('B16-10D')['brief']['Keterkaitan'])
check('ketergantungan persamaan kelas','B15-11C' in unit('B16-16D')['brief']['Keterkaitan'])
# Rebuilding cannot change target/spec/export bytes.
paths=[b.ROOT/s['target'] for s in specs.values()]+[b.D/f'{kind}_buku_{n}.json' for n in specs for kind in ['spec','export']]
before={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
b.build()
after={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
check('idempotensi lima belas berkas',before==after)
report={'statut':'PASS_LOCAL_NON_AUDIT','unites_corrigees':len(patches),'limite':'R03-L2-01..04 tetap terbuka: belum ada penulisan ulang lengkap B13–16 atau sampel acak per buku. Enumerasi finite bukan bukti umum. Uji lama saja tidak mengesahkan contoh baru.','controles':checks,'empreintes':after}
b.dump(b.D/'hasil_koreksi_audit_r03.json',report)
print('PASS LOCAL',len(checks),'pemeriksaan; temuan sistemik terbuka')
