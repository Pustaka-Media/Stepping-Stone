"""Regresi khusus tindak lanjut F-01–F-10; bukan audit independen."""
import hashlib
import json
import subprocess
from fractions import Fraction as F
from itertools import product
from regresi_target_r02 import ROOT,DATA,WORK,audit_authorized
from blueprint_tools.__main__ import TARGET,check_spec,render


def main():
    for n in range(7,12):
        audit_authorized(n)
        p=ROOT/TARGET/f'Blueprint Buku {n:02}.md'
        # Reject drift even if a future caller were to accept a matching edited spec.
        try:audit_authorized(n,p.read_text()+'\n')
        except AssertionError:pass
        else:raise AssertionError('Guard menerima perubahan tidak diizinkan')
        spec=json.loads((DATA/f'spec_buku_{n:02}.json').read_text());check_spec(spec)
        assert render(spec)==p.read_text()
    checks=0
    for c,a,b in product(map(F,[-2,-1,0,1,2]),repeat=3):
        new=b+c*a;assert new-c*a==b;checks+=1
    assert (1+F(-1))*F(3)==0 # self-row at c=-1 loses information
    # Weighted roots-of-unity evaluation independent from coefficient grouping fixture.
    # Exact Q(omega), omega^2+omega+1=0, represented by pairs a+b*omega.
    def add(z,w):return (z[0]+w[0],z[1]+w[1])
    def mul(z,w):
        a,b=z;c,d=w
        return (a*c-b*d,a*d+b*c-b*d)
    def power(z,k):
        r=(F(1),F(0))
        for _ in range(k%3):r=mul(r,z)
        return r
    omega=(F(0),F(1));sums=[]
    for r in range(3):
        total=(F(0),F(0))
        for k in range(3):
            value=(F(0),F(0))
            for j,a in enumerate([1,2,3,4,5]):
                value=add(value,mul((F(a),F(0)),power(omega,j*k)))
            total=add(total,mul(power(omega,-r*k),value))
        assert total[1]==0;sums.append(total[0]/3)
    assert sums==[5,7,3] and sum(sums)==15
    # F09: membership in kernel alone does not stop a chain.
    K=lambda v:(v[1],0)
    e1,e2=(1,0),(0,1)
    assert K(e1)==(0,0) and K(e2)==e1
    assert all(K(v)!=e2 for v in product(range(-2,3),repeat=2))
    from angka_buku_10_11 import fixtures
    from eksak_buku_10_11 import evaluate,compare
    case=next(r for r in fixtures(10) if r['operasi']=='coefficient_classes')
    assert compare(evaluate(case['operasi'],case['argumen']),case['harapan'])
    manifest=json.loads((DATA/'perubahan_diizinkan_audit_r02.json').read_text())
    for row in manifest['perubahan']:
        if row['temuan'] in ['F-06','F-07']:assert 'seluruh bukti' in row['sesudah'] or 'seluruh buktinya' in row['sesudah']
    title=json.loads((DATA/'spec_buku_10.json').read_text())['title']
    old=json.loads(subprocess.check_output(['git','show','64e52fc:'+str((DATA/'spec_buku_10.json').relative_to(ROOT))]))
    assert title==old['title']
    assert 'pemetaan_judul_buku_10' in json.loads((DATA/'peta_pembangunan_r02.json').read_text())
    # Preserve source-reading limits and original audit handoff inventory exactly.
    for name in ['sumber_riset.json','inventaris_audit_r02.json']:
        p=DATA/name
        assert p.read_bytes()==subprocess.check_output(['git','show','64e52fc:'+str(p.relative_to(ROOT))])
    assert '1/3' in (ROOT/TARGET/'Blueprint Buku 10.md').read_text()
    report=dict(status='PASS_LOKAL_EXECUTOR_BUKAN_PENGESAHAN_AUDITOR',laporan_auditor='63bde29',baseline='64e52fc',
      temuan_diterapkan=[f'F-{n:02}' for n in range(1,11)],jumlah_field_berubah=len(manifest['perubahan']),
      cek_operasi_baris=checks,filter_modulo_3=[int(x) for x in sums],
      inventaris_dan_ledger_tidak_diubah=True,guard_menolak_drift=True,
      target_sha256={str(n):hashlib.sha256((ROOT/TARGET/f'Blueprint Buku {n:02}.md').read_bytes()).hexdigest() for n in range(7,12)},
      batas='Semua temuan diterapkan sebagai tindak lanjut Executor; penutupan substantif menunggu pemeriksaan ulang Auditor.')
    (DATA/'hasil_perbaikan_audit_r02.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    lines=['# Tindak lanjut Executor atas Audit R02','',
      '## Acuan dan status','',
      'Branch Executor: `arena/b05be8bf-panduan-kerja-arena-agent`. Baseline target `64e52fcd20141ce367ab08377c097439d9a0ee3b`. Laporan Auditor: commit `63bde29`, branch `arena/c120a18b-panduan-kerja-arena-agent`, `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_AUDITOR/AUDIT_ALJABAR_LINIER_R02/AUDIT_R02_KONSOLIDASI.md` §3–6.',
      '',
      'Operator telah mengotorisasi penerapan perbaikan. F-01–F-10 diterapkan dan diverifikasi lokal oleh Executor; penutupan substantif menunggu pemeriksaan ulang Auditor. Tidak ada klaim seluruh rumpun PASS substantif. PR #17 tidak di-merge/ditutup. Tidak ada tanggal atau label revisi pada Blueprint.',
      '',
      '## Daftar tindak lanjut','',
      '| Temuan | Lokasi dan tindakan | Status |','|---|---|---|']
    for fid in [f'F-{i:02}' for i in range(1,10)]:
        group=[r for r in manifest['perubahan'] if r['temuan']==fid]
        locations='; '.join(f"B{r['buku']:02}-{r['ref']} → {r['field']}" for r in group)
        lines.append(f'| {fid} | {locations}; teks sebelum/sesudah persis pada `perubahan_diizinkan_audit_r02.json` | Diterapkan; uji lokal lulus; menunggu Auditor |')
    lines += ['| F-10 | Judul Buku 10 tetap; `peta_pembangunan_r02.json` → `pemetaan_judul_buku_10` menjelaskan aljabar 1–10, analitik 11–19, Möbius 20–21, integrasi 22 | Diterapkan; menunggu Auditor |',
      '',
      '## Keputusan matematika, overlap dan provenans','',
      '- F-01: penambahan baris berbeda reversibel untuk setiap c, termasuk nol. Ditulis invers eksplisit. Peringatan baris sendiri bukan pernyataan salah: ia adalah penskalaan (1+c) dan singular saat c=−1. Teks baru membedakan keduanya dan penskalaan c yang menuntut c≠0.',
      '- F-04: B10-7E tetap pemilik identitas/contoh n=4. B10-22A sekarang menguji semua kelas modulo 3 dengan filter berbobot; (5,7,3) dijumlahkan menjadi p(1)=15. Registry koefisien dan evaluasi independen dalam Q(ζ) sama, bukan sekadar mengganti angka 6.',
      '- F-05: B11-3E tetap pemilik definisi operator; B11-23B merujuknya dan mempertahankan pengayaan T^k, dengan k bilangan bulat nonnegatif.',
      '- F-06/F-07: memilih catatan lingkup seperti 13E, bukan riset baru. Ledger S35/S36 tidak diubah; tidak mengklaim chunk tambahan atau seluruh bukti terbaca. Argumen lokal dibedakan dari bukti sumber.',
      '- F-09: operator K dibatasi ke G_λ. Rantai diperpanjang iff vektor teratas berada di im K pada ruang tersebut. Tidak menyalin usulan bahwa ker K saja berarti berhenti atau ekuivalensi im K^(k+1) tanpa syarat; J₂(0) menyangkal versi terlalu kuat itu.',
      '- B10-19D tetap memakai residu 1/3; tidak dikembalikan ke kesalahan sumber 5/24.',
      '',
      '## Jalur dan gerbang reproduksi','',
      'Field authoring Buku 07–11 → builder masing-masing → brief/spec → `blueprint_tools run` → target. Tidak mengedit target dengan tangan. Tujuh label, jumlah Bab/Brief, Catatan dan judul dipertahankan. Metadata fixture mengikuti generator registry.',
      '',
      'Jalankan dari `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`, Python biasa, tanpa -O:',
      '',
      '```bash',
      'python3 angka_buku_10_11.py',
      'python3 bangun_r02.py',
      'python3 bangun_buku_08.py',
      'python3 bangun_buku_09.py',
      'python3 bangun_buku_10_11.py 10',
      'python3 bangun_buku_10_11.py 11',
      'for n in 07 08 09 10 11; do python3 -m blueprint_tools run "Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/spec_buku_$n.json" || exit; done',
      'python3 uji_r02.py',
      'python3 uji_buku_08.py',
      'python3 uji_buku_09.py',
      'python3 uji_buku_10_11.py',
      'python3 validasi_riset_10_11.py',
      'python3 uji_perbaikan_audit_r02.py',
      'git diff --check',
      '```',
      '',
      'Guard lama yang membekukan buku terdahulu kini membolehkan hanya field yang dienumerasi pada manifest audit, dibandingkan exact target baseline; bukan menerima semua perubahan spec. Uji negatif menolak drift tambahan. Uji matematika, skema, nesting, determinisme, idempotensi dan parser/export tetap dijalankan. Semua hasil lokal pada `hasil_validasi_07.json` sampai `hasil_validasi_11.json`, validator riset, dan `hasil_perbaikan_audit_r02.json`.',
      '',
      '## Jejak snapshot dan batas penutupan','',
      '`inventaris_audit_r02.json` serta `sumber_riset.json` dipertahankan byte-identik terhadap baseline. Status Auditor tidak diisi oleh Executor. SHA inventaris lama tetap menunjuk snapshot yang diaudit, bukan target sesudah perbaikan. SHA target baru tersedia pada `hasil_perbaikan_audit_r02.json`; baris tidak bergeser karena perubahan field satu baris.',
      '',
      'Laporan pembangunan, kandidat overlap dan kesiapan serah-terima sebelumnya adalah snapshot pra-perbaikan. Jangan memakai `siapkan_audit_r02.py` untuk menimpa jejak tersebut sebagai pengganti audit ulang. Untuk putaran ini gunakan laporan dan hasil tindak lanjut ini. Preview Logseq/EPUB masih belum dilakukan; koreksi glif tidak membuktikan seluruh rendering telah lulus.',
      '']
    (DATA/'laporan_tindak_lanjut_audit_r02.md').write_text('\n'.join(lines))
    print(report['status'])

if __name__=='__main__':main()
