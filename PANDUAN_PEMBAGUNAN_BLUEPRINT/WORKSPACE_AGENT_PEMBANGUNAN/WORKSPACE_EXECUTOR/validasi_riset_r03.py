"""Validasi bekal dan contoh lokal terpilih R03; bukan validasi Blueprint atau bukti umum."""
import hashlib
import json
from itertools import permutations,product
from math import gcd,lcm
from pathlib import Path
import subprocess

W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_03_TEORI_GRUP'

def main():
    sources=json.loads((D/'sumber_riset_r03.json').read_text())['sumber']
    ids={s['id'] for s in sources};assert len(ids)==len(sources)
    topics=[];snapshots={}
    for n in range(12,17):
        obj=json.loads((D/f'bekal_riset_buku_{n}.json').read_text())
        assert obj['buku']==n and obj['izin_membangun'] is False
        p=ROOT/obj['target'];content=p.read_bytes()
        assert hashlib.sha256(content).hexdigest()==obj['sha_target_sebelum']
        assert obj['judul_asli'] in content.decode() and obj['batas_asli'] in content.decode()
        assert content==subprocess.check_output(['git','show','HEAD:'+obj['target']],cwd=ROOT)
        snapshots[str(n)]=obj['sha_target_sebelum']
        for t in obj['topik']:
            assert set(t['sumber'])<=ids and t['sumber']
            for k in ['alasan_layak','fakta_metode_inti','syarat_batas','ide_contoh_lokal','miskonsepsi','keterkaitan_dan_pemilik']:
                assert t[k].strip()
            topics.append(t['id'])
    assert len(set(topics))==len(topics)
    # Rightmost permutation acts first.
    def compose(p,q):return tuple(p[q[i]] for i in range(len(p)))
    def inverse(p):return tuple(p.index(i) for i in range(len(p)))
    def identity(n):return tuple(range(n))
    def cycle(n,*items):
        p=list(range(n))
        for i,x in enumerate(items):p[x]=items[(i+1)%len(items)]
        return tuple(p)
    cases=[]
    def check(ident,got,want):
        assert got==want,(ident,got,want)
        cases.append(dict(id=ident,hasil=got,harapan=want,status='PASS_CONTOH_TERPILIH'))
    # Concrete noncommuting matrices and inverse order.
    def mul(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    a=[[1,1],[0,1]];b=[[1,0],[1,1]]
    check('B12-nonkomutatif',mul(a,b)!=mul(b,a),True)
    check('B12-invers-balik',mul(mul(a,b),mul([[1,0],[-1,1]],[[1,-1],[0,1]])),[[1,0],[0,1]])
    h={0,4,8}
    check('B12-uji-subgrup',all((x-y)%12 in h for x,y in product(h,repeat=2)),True)
    cosets={tuple(sorted((a+x)%12 for x in h)) for a in range(12)}
    check('B12-koset',[len(cosets),sorted(map(len,cosets))],[4,[3,3,3,3]])
    check('B13-gcd',[18//gcd(18,6),[k for k in range(18) if gcd(k,18)==1]],[3,[1,5,7,11,13,17]])
    p=compose(cycle(7,0,1,2),cycle(7,3,4,5,6));q=identity(7);order=0
    while True:
        q=compose(p,q);order+=1
        if q==identity(7):break
    inv=sum(p[i]>p[j] for i in range(7) for j in range(i+1,7))
    check('B13-siklus-tanda',[order,(-1)**inv],[12,-1])
    s3=list(permutations(range(3)));e=identity(3);t=cycle(3,0,1);b=cycle(3,0,2);H={e,t}
    left=lambda g:frozenset(compose(g,h) for h in H)
    check('B14-gagal-bebas-wakil',left(b)!=left(compose(t,b)),True)
    check('B14-kernel-map-mod4',[x for x in range(12) if x%4==0],[0,4,8])
    check('B14-rantai-quotient',[24//2,6//2,(24//2)//(6//2)],[12,3,4])
    check('B15-orbit-stabilizer',[len({g[0] for g in s3}),len([g for g in s3 if g[0]==0])],[3,2])
    conj=lambda g,x:compose(compose(g,x),inverse(g))
    classes={frozenset(conj(g,x) for g in s3) for x in s3}
    check('B15-kelas-S3',sorted(map(len,classes)),[1,2,3])
    words=list(product(range(2),repeat=6));rotate=lambda x,k:x[k:]+x[:k]
    fixes=[sum(rotate(x,k)==x for x in words) for k in range(6)]
    orbits={min(rotate(x,k) for k in range(6)) for x in words}
    check('B15-Burnside',[fixes,sum(fixes)//6,len(orbits)],[[64,2,4,8,4,2],14,14])
    counts=[]
    for moduli in [(8,),(4,2),(2,2,2)]:
        elements=list(product(*(range(m) for m in moduli)))
        counts.append(sum(lcm(*(m//gcd(x,m) for x,m in zip(v,moduli)))==2 for v in elements))
    check('B16-abelian-orde2',counts,[1,3,7])
    check('B16-Sylow20',[n for n in range(1,5) if 4%n==0 and n%5==1],[1])
    s4=list(permutations(range(4)))
    even=lambda p:sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0
    a4=[p for p in s4 if even(p)]
    v4={identity(4),compose(cycle(4,0,1),cycle(4,2,3)),compose(cycle(4,0,2),cycle(4,1,3)),compose(cycle(4,0,3),cycle(4,1,2))}
    check('B16-A4-V4',[len(a4),len(v4),all(conj(g,x) in v4 for g,x in product(a4,v4))],[12,4,True])
    assert not subprocess.check_output(['git','diff','--name-only','HEAD','--','BLUEPRINT_PRODUKSI_EBOOK'],cwd=ROOT).strip()
    result=dict(status='PASS_BEKAL_DAN_CONTOH_TERPILIH_BUKAN_AUDIT',jumlah_buku=5,jumlah_topik=len(topics),jumlah_bab_sumber=len(sources),
      karya_utama_independen=1,jumlah_cek_lokal=len(cases),contoh=cases,sha_target_tetap=snapshots,
      blueprint_tidak_diubah=True,izin_membangun=False,
      batas='Tidak memverifikasi seluruh bukti/semua fakta sumber. CFSG lengkap dan bukti dekomposisi/keunikan masih celah. Bukan izin membangun.')
    (D/'hasil_validasi_riset_r03.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(result['status'])

if __name__=='__main__':main()
