"""Validasi catatan riset lokal; tidak membangun target atau mengakses internet."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import subprocess
from matriks_eksak import matrix, mul, add, sub, scale, power, inverse, rank, eye

W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER'
BASE='a5007e029b03cb7bd8d940ee81c1b5196935bd75'
TARGET=ROOT/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier'

def main():
    out=D/'hasil_validasi_riset_10_11.json';out.unlink(missing_ok=True)
    ledger=json.loads((D/'sumber_riset.json').read_text())['sumber']
    ids=[x['id'] for x in ledger];assert len(ids)==len(set(ids))
    all_topics=[]
    for n in [10,11]:
        obj=json.loads((D/f'bekal_riset_buku_{n}.json').read_text())
        assert obj['buku']==n and obj['izin_membangun'] is False
        assert obj['status']=='riset_dicatat_menunggu_persetujuan_pembangunan'
        text=(D/f'catatan_riset_buku_{n}.md').read_text()
        for row in obj['topik']:
            assert row['id'].startswith(f'B{n}-T') and row['id'] in text
            for key in ['topik','kelayakan','inti_dan_metode','syarat_dan_batas','ide_contoh_lokal','miskonsepsi','asal_contoh']:
                assert isinstance(row[key],str) and row[key].strip(),(row['id'],key)
            assert row['sumber'] and set(row['sumber'])<=set(ids)
            assert row['status']=='layak_diusulkan_bukan_bab_final'
        all_topics+=obj['topik']
        from regresi_target_r02 import active_or_stub
        active_or_stub(n,BASE)
    assert len({t['id'] for t in all_topics})==len(all_topics)
    preserved={}
    for n in range(7,12):
        p=TARGET/f'Blueprint Buku {n:02}.md'
        before=subprocess.check_output(['git','show',BASE+':'+str(p.relative_to(ROOT))],cwd=ROOT)
        if n in [7,8,9]:
            from regresi_target_r02 import audit_authorized
            audit_authorized(n)
        else:active_or_stub(n,BASE)
        preserved[str(n)]=hashlib.sha256(before).hexdigest()
    rules=(W/'Data Hasil Riset/README_RISET_PARALEL.md').read_text()
    assert 'Gerbang berhenti wajib' in rules and 'Bangun dari catatan lokal setelah izin' in rules
    # Selected research examples, not a claim of full production fixture coverage.
    checks=0
    re,im=F(11,5),F(-2,5)
    assert (re-2*im,2*re+im)==(3,4);checks+=1
    assert sum((1j)**k for k in range(4))==0 and sum((1j)**(4*k) for k in range(4))==4;checks+=1
    # Fourth roots of -16: angles pi/4+k*pi/2; each fourth angle is pi modulo 2pi.
    assert all((4*(F(1,4)+F(k,2)))%2==1 for k in range(4)) and 2**4==16;checks+=1
    T=lambda z:(z-1j)/(z+1j)
    assert [T(z) for z in [1j,0,-1,1]]==[0,-1,1j,-1j];checks+=1
    for z in [1j,2j,1+1j,-2+3j]:
        w=T(z);assert abs(w)<1 and abs(1j*(1+w)/(1-w)-z)<1e-12;checks+=1
    a=[[2,1],[0,3]];p=[[1,1],[0,1]];d=[[2,0],[0,3]]
    assert mul(a,p)==mul(p,d) and mul(mul(p,d),inverse(p))==matrix(a);checks+=1
    assert add(sub(power(a,2),scale(5,a)),scale(6,eye(2)))==[[0,0],[0,0]];checks+=1
    for k in range(7):
        assert power(a,k)==[[F(2**k),F(3**k-2**k)],[F(0),F(3**k)]];checks+=1
    nil=[[0,1,0],[0,0,1],[0,0,0]]
    assert [3-rank(power(nil,k)) for k in [1,2,3]]==[1,2,3];checks+=1
    assert [sum(min(k,s) for s in [4,2]) for k in range(6)]==[0,2,4,5,6,6];checks+=1
    sym=[[2,1],[1,2]];q=[[1,1],[1,-1]]
    assert mul(sym,q)==mul(q,[[3,0],[0,1]]) and mul(q,q)==scale(2,eye(2));checks+=1
    assert F(1,6)+F(1,6)==F(1,3)!=F(5,24);checks+=1 # source residue correction
    assert 1+F(-1,2)+F(-1,2)==0;checks+=1
    report=dict(status='PASS',jenis='validasi_catatan_riset_bukan_produksi',baseline_target=BASE,
      jumlah_topik=len(all_topics),sumber_baru=[x['id'] for x in ledger if int(x['id'].split('S')[-1])>=26],
      pemeriksaan_contoh_terpilih=checks,sha_snapshot_riset_07_sampai_11=preserved,
      buku_07_08_09_hanya_perbaikan_audit_diizinkan=True,buku_10_11_spec_aktif_atau_stub_valid=True,
      referensi_sumber_dan_field_lengkap=True,izin_pembangunan_snapshot_riset=False,izin_pembangunan_aktif=True,
      batas='Contoh kompleks Cayley memakai toleransi float untuk rekonstruksi; matriks/koefisien rasional memakai Fraction. Tidak mengaudit seluruh bukti atau semua digit; belum fixture produksi.',
      tindak_lanjut='Izin pembangunan terbaru telah diberikan; snapshot riset tetap historis, status aktif mengikuti peta pembangunan.')
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('PASS: bekal riset valid; target aktif/stub sinkron sesuai fase.')

if __name__=='__main__':main()
