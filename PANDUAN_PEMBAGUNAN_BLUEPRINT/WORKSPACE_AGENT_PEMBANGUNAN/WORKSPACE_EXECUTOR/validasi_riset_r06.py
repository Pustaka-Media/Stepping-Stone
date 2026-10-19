"""Cek bekal R06 dan contoh lokal; tidak mengeksekusi Sage/GAP/Lean atau mengaudit bukti umum."""
import hashlib
import json
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb,gcd,lcm
from pathlib import Path
import subprocess

W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_06_ALJABAR_KHUSUS'

def main():
    ledger=json.loads((D/'sumber_riset_r06.json').read_text())['sumber']
    source_ids={s['id'] for s in ledger};assert len(source_ids)==len(ledger)
    ids=[];hashes={}
    for n in range(28,34):
        o=json.loads((D/f'bekal_riset_buku_{n}.json').read_text());assert o['buku']==n and o['izin_membangun'] is False
        raw=(ROOT/o['target']).read_bytes()
        assert raw==subprocess.check_output(['git','show','HEAD:'+o['target']],cwd=ROOT)
        assert hashlib.sha256(raw).hexdigest()==o['sha_target_sebelum']
        assert o['judul_asli'] in raw.decode() and o['batas_asli'] in raw.decode()
        hashes[str(n)]=o['sha_target_sebelum'];md=(D/f'catatan_riset_buku_{n}.md').read_text()
        for t in o['topik']:
            ids.append(t['id']);assert t['sumber'] and set(t['sumber'])<=source_ids
            assert t['id'] in md
            for key in ['topik','alasan_layak','fakta_metode_inti','syarat_batas','ide_contoh_lokal','miskonsepsi','keterkaitan_dan_pemilik']:
                assert t[key].strip() and t[key] in md
    assert len(ids)==len(set(ids))==18
    cases=[]
    def check(ident,got,want):
        assert got==want,(ident,got,want)
        cases.append(dict(id=ident,hasil=got,harapan=want,status='PASS_CONTOH_TERPILIH'))
    left=lambda x,y:x
    check('B28-left-zero-asosiatif',all(left(left(a,b),c)==left(a,left(b,c)) for a,b,c in product(range(2),repeat=3)),True)
    check('B28-left-zero-tanpa-identitas',[e for e in range(2) if all(left(e,x)==x and left(x,e)==x for x in range(2))],[])
    trunc=lambda a,b:min(3,a+b)
    check('B28-truncated-associative',all(trunc(trunc(a,b),c)==trunc(a,trunc(b,c)) for a,b,c in product(range(4),repeat=3)),True)
    part=[0,1,1,2]
    check('B28-partisi-bukan-kongruensi',[part[1]==part[2],part[trunc(1,1)]==part[trunc(2,1)]],[True,False])
    check('B28-mod3-kompatibel',all((a+b)%3==((a%3)+(b%3))%3 for a,b in product(range(12),repeat=2)),True)
    check('B29-tensor-rank2',1*1-0*0,1)
    check('B29-kontraksi',[1*2+3*3,2*2+4*3],[11,16])
    u=[1,1,0];v=[0,1,1]
    check('B29-wedge-minors',[u[i]*v[j]-u[j]*v[i] for i,j in [(0,1),(0,2),(1,2)]],[1,1,1])
    check('B29-exterior-dim',[comb(3,r) for r in range(4)],[1,3,3,1])
    # Formal associative word polynomials, no assumption about commutativity.
    def plus(*polys):
        out=Counter()
        for p in polys:
            for w,c in p.items():out[w]+=c
        return {w:c for w,c in out.items() if c}
    def times(p,q):
        out=Counter()
        for a,x in p.items():
            for b,y in q.items():out[a+b]+=x*y
        return dict(out)
    def neg(p):return {w:-c for w,c in p.items()}
    def bracket(p,q):return plus(times(p,q),neg(times(q,p)))
    x,y,z=({'x':1},{'y':1},{'z':1})
    check('B30-Jacobi-formal',plus(bracket(x,bracket(y,z)),bracket(y,bracket(z,x)),bracket(z,bracket(x,y))),{})
    check('B30-ad-derivasi-formal',plus(bracket(x,bracket(y,z)),neg(bracket(bracket(x,y),z)),neg(bracket(y,bracket(x,z)))),{})
    def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    def sub(a,b):return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
    def cb(a,b):return sub(mm(a,b),mm(b,a))
    e=[[0,1],[0,0]];f=[[0,0],[1,0]];h=[[1,0],[0,-1]]
    check('B30-sl2',[cb(h,e),cb(h,f),cb(e,f)],[[[0,2],[0,0]],[[0,0],[-2,0]],h])
    chars=[[1,1,1],[1,-1,1],[2,0,-1]];weights=[1,3,2]
    inner=lambda a,b:sum((F(w*x*y,6) for w,x,y in zip(weights,a,b)),F(0))
    check('B31-Gram-S3',[[int(inner(a,b)) for b in chars] for a in chars],[[1,0,0],[0,1,0],[0,0,1]])
    # Check exact Gram before integer conversion too.
    assert all(inner(a,b)==int(i==j) for i,a in enumerate(chars) for j,b in enumerate(chars))
    check('B31-multiplicities-permutation',[int(inner([3,1,0],r)) for r in chars],[1,0,1])
    check('B31-multiplicities-regular',[int(inner([6,0,0],r)) for r in chars],[1,1,2])
    j=[[1,1],[0,1]]
    check('B31-modular-J2',[[a%2 for a in row] for row in mm(j,j)],[[1,0],[0,1]])
    check('B31-tanpa-invariant-complement',[a for a in range(2) if ((a+1)%2,1)==(a,1)],[])
    # Average a projection onto the constant line for the C2 swap representation.
    swap=[[0,1],[1,0]];p=[[1,0],[1,0]]
    conjugate=mm(mm(swap,p),swap)
    avg=[[F(a+b,2) for a,b in zip(ar,br)] for ar,br in zip(p,conjugate)]
    check('B31-averaging',avg,[[F(1,2),F(1,2)],[F(1,2),F(1,2)]])
    check('B31-averaging-idempoten',mm(avg,avg),avg)
    # Finite Boolean masks represent subsets, bitwise operations implement set operations.
    check('B32-komplemen-unik',[[b for b in range(4) if (a&b)==0 and (a|b)==3] for a in range(4)],[[3],[2],[1],[0]])
    check('B32-three-atoms',len(list(range(1<<3))),8)
    check('B32-switching-reduction',[(a|b)&(a|(1-b))&(a|b) for a,b in product(range(2),repeat=2)],[0,0,1,1])
    def operations(elements,le):
        def bound(a,b,upper):
            candidates=[x for x in elements if (le(a,x) and le(b,x) if upper else le(x,a) and le(x,b))]
            extrema=[x for x in candidates if all(le(x,y) if upper else le(y,x) for y in candidates)]
            assert len(extrema)==1
            return extrema[0]
        return (lambda a,b:bound(a,b,False)),(lambda a,b:bound(a,b,True))
    divisors=[1,2,3,4,6,12];meet,join=operations(divisors,lambda a,b:b%a==0)
    check('B33-divisor-lattice',[join(2,3),meet(4,6),join(4,6)],[6,2,12])
    assert all(meet(a,b)==gcd(a,b) and join(a,b)==lcm(a,b) for a,b in product(divisors,repeat=2))
    meet,join=operations(list(range(5)),lambda a,b:a==b or a==0 or b==4)
    check('B33-M3-witness',[meet(1,join(2,3)),join(meet(1,2),meet(1,3))],[1,0])
    check('B33-M3-complements',[b for b in range(5) if meet(1,b)==0 and join(1,b)==4],[2,3])
    meet,join=operations([0,1,2],lambda a,b:a<=b)
    check('B33-chain-distributive',all(meet(a,join(b,c))==join(meet(a,b),meet(a,c)) for a,b,c in product(range(3),repeat=3)),True)
    check('B33-chain-no-complement',[b for b in range(3) if meet(1,b)==0 and join(1,b)==2],[])
    # JSON serializable exact rational outputs; never float approximation.
    def encode(o):return str(o) if isinstance(o,F) else o
    assert not subprocess.check_output(['git','diff','--name-only','HEAD','--','BLUEPRINT_PRODUKSI_EBOOK'],cwd=ROOT).strip()
    report=dict(status='PASS_BEKAL_DAN_CONTOH_TERPILIH_BUKAN_AUDIT',jumlah_buku=6,jumlah_topik=len(ids),jumlah_entri_sumber=len(ledger),jumlah_cek_lokal=len(cases),contoh=cases,sha_target_tetap=hashes,blueprint_tidak_diubah=True,izin_membangun=False,batas='Cek contoh/formal associative words, bukan verifikasi seluruh sumber/teorema. Sage/GAP/Lean tidak dijalankan. Orthogonality dan teori representasi umum belum dibaca buktinya penuh.')
    (D/'hasil_validasi_riset_r06.json').write_text(json.dumps(report,ensure_ascii=False,indent=2,default=encode)+'\n')
    print(report['status'])

if __name__=='__main__':main()
