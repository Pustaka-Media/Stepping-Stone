"""Cek struktur bekal dan contoh eksak terpilih R04, bukan pembuktian umum atau audit."""
import hashlib
import json
from itertools import product
from pathlib import Path
import subprocess

W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS'

def main():
    ledger=json.loads((D/'sumber_riset_r04.json').read_text())['sumber']
    source_ids={s['id'] for s in ledger};assert len(source_ids)==len(ledger)
    ids=[];hashes={}
    for n in range(17,23):
        o=json.loads((D/f'bekal_riset_buku_{n}.json').read_text());assert o['buku']==n and o['izin_membangun'] is False
        p=ROOT/o['target'];raw=p.read_bytes()
        assert raw==subprocess.check_output(['git','show','HEAD:'+o['target']],cwd=ROOT)
        assert hashlib.sha256(raw).hexdigest()==o['sha_target_sebelum']
        assert o['judul_asli'] in raw.decode() and o['batas_asli'] in raw.decode()
        hashes[str(n)]=o['sha_target_sebelum']
        for t in o['topik']:
            ids.append(t['id']);assert t['sumber'] and set(t['sumber'])<=source_ids
            for field in ['topik','alasan_layak','fakta_metode_inti','syarat_batas','ide_contoh_lokal','miskonsepsi','keterkaitan_dan_pemilik']:
                assert t[field].strip()
                assert t[field] in (D/f'catatan_riset_buku_{n}.md').read_text(), 'Markdown tidak sinkron dengan JSON'
            assert t['id'] in (D/f'catatan_riset_buku_{n}.md').read_text()
    assert len(ids)==len(set(ids))
    cases=[]
    def check(ident,got,want):
        assert got==want,(ident,got,want)
        cases.append(dict(id=ident,hasil=got,harapan=want,status='PASS_CONTOH_TERPILIH'))
    check('B17-unit-Z12',[a for a in range(12) if any(a*b%12==1 for b in range(12))],[1,5,7,11])
    check('B17-idempoten-Z12',[a for a in range(12) if a*a%12==a],[0,1,4,9])
    check('B17-nilpoten',[3*4%12,6*6%12],[0,0])
    def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    u=[[0,1],[0,0]];v=[[0,0],[1,0]]
    check('B17-matrix-units',[mm(u,u),mm(u,v),mm(v,u)],[[[0,0],[0,0]],[[1,0],[0,0]],[[0,0],[0,1]]])
    check('B18-evaluasi-F5',(2**2+1)%5,0)
    image={(x%3,x%5) for x in range(15)}
    check('B18-CRT-bijeksi',len(image),15)
    check('B18-CRT-operasi',all(((a+b)%15%3,(a+b)%15%5)==((a%3+b%3)%3,(a%5+b%5)%5) and ((a*b)%15%3,(a*b)%15%5)==((a%3*(b%3))%3,(a%5*(b%5))%5) for a,b in product(range(15),repeat=2)),True)
    # Gaussian arithmetic is an integer pair, no float rounding.
    def cm(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    z=cm((3,1),(3,1));check('B19-Gaussian-sisa',[7-z[0],5-z[1],(-1)**2+(-1)**2,3**2+1],[ -1,-1,2,10])
    # 2*Bezout identity: f-(x-1)g=2, coefficients constant-first.
    def polymul(a,b):
        out=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):out[i+j]+=x*y
        return out
    prod=polymul([-1,1],[1,1])
    check('B19-Bezout-koefisien',[a-b for a,b in zip([1,0,1],prod)],[2,0,0])
    check('B19-perubahan-F2',[a%2 for a in polymul([1,1],[1,1])],[1,0,1])
    # In Q[s]/(s^2-2), multiply a+b*s exactly.
    def qm(z,w):return (z[0]*w[0]+2*z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    check('B20-inverse',qm((1,1),(-1,1)),(1,0))
    check('B20-generator-dependen',qm((0,2),(0,2)),(8,0))
    # Sign automorphisms on the formal biquadratic basis (1,sqrt2,sqrt3,sqrt6).
    fixed=[]
    for a,b in [(-1,1),(1,-1),(-1,-1)]:fixed.append([i for i,s in enumerate([1,a,b,a*b]) if s==1])
    check('B21-fixed-basis',fixed,[[0,2],[0,1],[0,3]])
    # x^2*((x+x^-1)^2+(x+x^-1)-1)=x^4+x^3+x^2+x+1.
    terms={}
    def add(k,a):terms[k]=terms.get(k,0)+a
    for i,a in [(1,1),(-1,1)]:
        for j,b in [(1,1),(-1,1)]:add(2+i+j,a*b)
        add(2+i,a)
    add(2,-1)
    check('B21-quintic-reduction',[terms.get(i,0) for i in range(5)],[1,1,1,1,1])
    # Binary polynomials: coefficient x^j is bit j. All expected outputs literal.
    def rem(a,b):
        assert b>0
        while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
        return a
    def mul(a,b,f):
        r=0
        while b:
            if b&1:r^=a
            a<<=1;b>>=1
        return rem(r,f)
    def power(a,k,f):
        r=1
        for _ in range(k):r=mul(r,a,f)
        return r
    def order(a,f):
        for k in range(1,1<<(f.bit_length()-1)):
            if power(a,k,f)==1:return k
        return None
    def irreducible(f):
        deg=f.bit_length()-1
        return all(rem(f,g)!=0 for d in range(1,deg//2+1) for g in range(1<<d,1<<(d+1)))
    check('B22-F4',[irreducible(0b111),mul(2,2,0b111),order(2,0b111)],[True,3,3])
    check('B22-primitif-atau-bukan',[irreducible(0b11111),order(2,0b11111),irreducible(0b10011),order(2,0b10011)],[True,5,True,15])
    f=0b10011
    check('B22-subfields-fixed',[[a for a in range(16) if power(a,4,f)==a],[a for a in range(16) if power(a,2,f)==a]],[[0,1,6,7],[0,1]])
    check('B22-Frobenius',len({power(a,2,f) for a in range(16)})==16 and all(power(a,16,f)==a for a in range(16)),True)
    assert not subprocess.check_output(['git','diff','--name-only','HEAD','--','BLUEPRINT_PRODUKSI_EBOOK'],cwd=ROOT).strip()
    report=dict(status='PASS_BEKAL_DAN_CONTOH_TERPILIH_BUKAN_AUDIT',jumlah_buku=6,jumlah_topik=len(ids),jumlah_entri_sumber=len(ledger),karya_utama=1,dokumentasi_independen=1,jumlah_cek_lokal=len(cases),contoh=cases,sha_target_tetap=hashes,blueprint_tidak_diubah=True,izin_membangun=False,batas='Cek hanya contoh terpilih, bukan semua fakta/bukti. Tidak menjalankan Sage. Bukti klosur, arah converse solvabilitas dan generalisasi Galois tetap celah.')
    report['konteks_snapshot'] = {'fase': 'PRA_PEMBANGUNAN', 'commit_berlaku': '63ae16a95ee40f0e0763d22830d0cbe4637118c9', 'arti_field_historis': 'sha_target_tetap dan blueprint_tidak_diubah hanya memeriksa kerangka sebelum pembangunan, bukan target produk sekarang. Nilai historis dipertahankan; hasil produksi ada di hasil_pembangunan_r04.json.'}
    (D/'hasil_validasi_riset_r04.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(report['status'])

if __name__=='__main__':main()
